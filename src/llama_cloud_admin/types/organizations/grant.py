# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from ..._utils import PropertyInfo
from ..._models import BaseModel

__all__ = [
    "Grant",
    "Principal",
    "PrincipalInvitePrincipal",
    "PrincipalUserPrincipal",
    "Scope",
    "ScopeOrganizationScope",
    "ScopeProjectScope",
]


class PrincipalInvitePrincipal(BaseModel):
    """A pending invitation that holds a grant until someone accepts it."""

    email: str
    """The email address the invitation was sent to."""

    type: Optional[Literal["invite"]] = None
    """Always `invite`."""


class PrincipalUserPrincipal(BaseModel):
    """A user who holds a grant."""

    user_id: str
    """The user's ID."""

    email: Optional[str] = None
    """The user's email address, when known."""

    type: Optional[Literal["user"]] = None
    """Always `user`."""


Principal: TypeAlias = Annotated[
    Union[PrincipalInvitePrincipal, PrincipalUserPrincipal], PropertyInfo(discriminator="type")
]


class ScopeOrganizationScope(BaseModel):
    """A grant held on an organization, which covers its projects as its role allows."""

    organization_id: str
    """The organization's ID."""

    type: Optional[Literal["organization"]] = None
    """Always `organization`."""


class ScopeProjectScope(BaseModel):
    """A grant held on one project."""

    project_id: str
    """The project's ID."""

    type: Optional[Literal["project"]] = None
    """Always `project`."""


Scope: TypeAlias = Annotated[Union[ScopeOrganizationScope, ScopeProjectScope], PropertyInfo(discriminator="type")]


class Grant(BaseModel):
    """A role one principal holds on an organization or one of its projects."""

    id: str
    """The grant's ID."""

    created_at: datetime
    """When the grant was created."""

    principal: Principal
    """Who holds the role."""

    role: Literal["admin", "agent_viewer", "viewer", "viewer_v2"]
    """The role held."""

    scope: Scope
    """Where the role is held."""

    updated_at: datetime
    """When the grant last changed."""
