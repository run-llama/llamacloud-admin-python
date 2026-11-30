# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .grant import Grant
from ..._models import BaseModel

__all__ = ["UserSetAccessResponse"]


class UserSetAccessResponse(BaseModel):
    """The grants a member holds in an organization after their access was set."""

    grants: List[Grant]
    """The member's grants, newest first."""

    user_id: str
    """The member's user ID."""
