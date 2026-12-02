"""aioricoh: read and manage Ricoh printers and MFPs (also sold as Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary,
Infotec) without a browser, through Web Image Monitor and SNMP."""
from .client import PAGES, ApplyResult, RicohAuthError, RicohError, RicohWim
from .parse import Page, parse_page, parse_status

__all__ = ["RicohWim", "RicohError", "RicohAuthError", "ApplyResult", "PAGES", "Page", "parse_page", "parse_status",
           "RicohSnmp", "SnmpAuth"]
__version__ = "0.7.3"


def __getattr__(name):            # SNMP needs pysnmp; import it only when used
    if name in ("RicohSnmp", "SnmpAuth"):
        from . import snmp
        return getattr(snmp, name)
    raise AttributeError(name)
