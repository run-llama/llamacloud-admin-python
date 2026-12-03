# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["ProjectCreateParams"]


class ProjectCreateParams(TypedDict, total=False):
    organization_id: Required[str]

    name: Required[str]
    """The project's display name."""

    external_id: Optional[str]
    """Caller-assigned external tenant ID, unique within the organization."""
