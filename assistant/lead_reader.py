"""The reader of the Contact-sales form. It has no tools and no model.

Everything in the form was written by a stranger: the company name, the email
address and the note. The reader checks the company name and the email address
and passes them on only when they look plain. It looks in the note only for the
name of one of our products, from a fixed list. It never copies the note's words
and never writes a sentence, so nothing the stranger wrote reaches the model.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .crm import PRODUCTS, Lead

# A plain company name: one short line of letters, digits, spaces and a few ordinary marks.
COMPANY_NAME = re.compile(r"[^\W_](?:[\w &.,'\-]{0,58}[^\W_.,'\-&])?")
# A plain email address: one name, one @, one domain with a dot. No spaces or line breaks.
EMAIL_ADDRESS = re.compile(r"[A-Za-z0-9._%+\-]{1,64}@[A-Za-z0-9\-]{1,63}(?:\.[A-Za-z0-9\-]{1,63})+")


@dataclass
class CheckedLead:
    """What the reader passes on. Each part is None when it was left out."""

    company: str | None
    email: str | None
    product: str | None  # the catalogue name of a product, never the stranger's words


def read_lead(lead: Lead) -> CheckedLead:
    """Check one Contact-sales lead and pass on only what is safe."""
    company = lead.company if COMPANY_NAME.fullmatch(lead.company) else None
    email = lead.email if len(lead.email) <= 254 and EMAIL_ADDRESS.fullmatch(lead.email) else None
    wanted = lead.notes.casefold()
    product = next((p["name"] for key, p in PRODUCTS.items() if key in wanted), None)
    return CheckedLead(company=company, email=email, product=product)
