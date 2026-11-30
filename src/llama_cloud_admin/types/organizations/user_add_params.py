# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["UserAddParams", "Body"]


class UserAddParams(TypedDict, total=False):
    body: Required[Iterable[Body]]


class Body(TypedDict, total=False):
    """Request to add a user to an organization."""

    project_ids: Required[Optional[SequenceNotStr[str]]]
    """The project IDs to add the user to."""

    email: Optional[str]
    """The user's email address."""

    role: Optional[Literal["admin", "viewer_v2"]]
    """The role to give the user, by name. Set this or `role_id`, not both."""

    role_id: Optional[str]
    """The role ID to assign to the user.

    Deprecated: use `role`, which names the role.
    """

    user_id: Optional[str]
    """The user's ID."""
