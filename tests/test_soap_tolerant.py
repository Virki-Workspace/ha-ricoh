import asyncio

from aioricoh.soap import DeviceObject, RicohSoap, RicohSoapError


class _Fake(RicohSoap):
    """getObject refuses the field 'bad' (and everything on object 3), like an MP C3003 does."""
    def __init__(self):
        self.base, self.calls = "https://192.0.2.1", 0

    async def _object(self, sid, oid, names):
        self.calls += 1
        if oid == 3 or "bad" in names:
            raise RicohSoapError("getObject: RDH error", "COMMON_BAD_PARAMETER")
        o = DeviceObject(oid, f"user{oid}", "usageControl.userRestrict")
        o.fields.update({n: "off" for n in names})
        return o

    async def _objects(self, sid, cls):
        return [1, 2, 3, 4]

    async def _capability(self, sid, oid):
        return [{"name": n} for n in ("copyBlack", "bad", "printerBlack")]


def test_refused_fields_learned_and_empty_object_skipped():
    f = _Fake()

    async def run():
        import contextlib

        @contextlib.asynccontextmanager
        async def sess(*a, **k):
            yield "sid"
        f._sess = sess
        return await f._read_class("usageControl.userRestrict")
    objs, _ = asyncio.run(run())
    assert [o.oid for o in objs] == [1, 2, 4]                  # object 3 refused completely: skipped, not an error
    assert objs[0].fields["_unreadable"] == "bad"
    assert "bad" not in objs[1].fields and "copyBlack" in objs[1].fields
    assert f.calls == 1 + 3 + 1 + 1 + 2 + 1                    # first object field by field, then one call each
