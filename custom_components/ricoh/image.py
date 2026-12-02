"""The device's own picture, as its home page shows it (fetched from the device; nothing is bundled)."""
from __future__ import annotations

from homeassistant.components.image import ImageEntity
from homeassistant.util import dt as dt_util

from .entity import RicohEntity


async def async_setup_entry(hass, entry, async_add_entities):
    c = entry.runtime_data
    if (c.data.get("web") or {}).get("picture"):
        async_add_entities([RicohPicture(hass, c)])
    if c.settings is not None:
        from .settings_entity import add_when_ready
        add_when_ready(c.settings, async_add_entities,
                       lambda d: [RicohPanel(hass, c)] if d.get("controls", {}).get("panel_screen") else [])


def _transparent(jpeg: bytes) -> bytes:
    """Make only the white background around the device transparent (flood fill from the edges), so the picture
    sits on light and dark themes alike without punching holes in the white parts of the device itself."""
    import io
    from PIL import Image, ImageDraw
    im = Image.open(io.BytesIO(jpeg)).convert("RGBA")
    w, h = im.size
    seeds = [(x, y) for x in range(0, w, 8) for y in (0, h - 1)] + [(x, y) for y in range(0, h, 8) for x in (0, w - 1)]
    for xy in seeds:
        r, g, b, a = im.getpixel(xy)
        if a and r > 235 and g > 235 and b > 235:
            ImageDraw.floodfill(im, xy, (255, 255, 255, 0), thresh=24)
    bbox = im.getchannel("A").getbbox()
    if bbox:
        im = im.crop(bbox)
    # square canvas with a transparent margin, scaled up smoothly: dashboard cards fill a square and would otherwise
    # cut the (portrait) device off; the device's picture is small (about 90 x 170)
    side = 320
    scale = (side * 0.9) / max(im.size)
    im = im.resize((max(1, round(im.size[0] * scale)), max(1, round(im.size[1] * scale))), Image.LANCZOS)
    canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
    canvas.alpha_composite(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2))
    im = canvas
    out = io.BytesIO()
    im.save(out, "PNG")
    return out.getvalue()


class RicohPicture(RicohEntity, ImageEntity):
    _attr_content_type = "image/jpeg"
    _attr_translation_key = "picture"

    def __init__(self, hass, c):
        RicohEntity.__init__(self, c, "picture")
        ImageEntity.__init__(self, hass)
        self._path = None

    def _handle_coordinator_update(self) -> None:
        p = (self.coordinator.data.get("web") or {}).get("picture")
        if p and p != self._path:
            self._path = p
            self._attr_image_last_updated = dt_util.utcnow()
            self._cached_image = None
        super()._handle_coordinator_update()

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    async def async_image(self) -> bytes | None:
        c = self.coordinator
        base = c.wim.base or f"http://{c.host}"
        if not self._path:
            return None
        async with c._session.get(base + self._path, ssl=False, timeout=15) as r:
            if r.status != 200:
                return None
            raw = await r.read()
        try:
            data = await self.hass.async_add_executor_job(_transparent, raw)
            self._attr_content_type = "image/png"
            return data
        except Exception:                        # noqa: BLE001 - fall back to the picture as the device sends it
            self._attr_content_type = r.headers.get("Content-Type", "image/jpeg").split(";")[0]
            return raw


class RicohPanel(RicohEntity, ImageEntity):
    """What the operation panel shows now ("Screen Monitoring"), refreshed with every poll while someone looks."""
    _attr_content_type = "image/png"
    _attr_translation_key = "panel_screen"

    def __init__(self, hass, c):
        RicohEntity.__init__(self, c, "panel_screen")
        ImageEntity.__init__(self, hass)
        self._attr_image_last_updated = dt_util.utcnow()

    def _handle_coordinator_update(self) -> None:
        self._attr_image_last_updated = dt_util.utcnow()
        self._cached_image = None
        super()._handle_coordinator_update()

    async def async_image(self) -> bytes | None:
        s = self.coordinator.settings
        w = s.wim()
        try:
            data = await w.panel_screen()
        finally:
            await w.logout()
        if data and data[:4] == b"\x89PNG":
            self._attr_content_type = "image/png"
        elif data and data[:2] == b"\xff\xd8":
            self._attr_content_type = "image/jpeg"
        return data
