# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Iterable, Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncPaginatedCursor, AsyncPaginatedCursor
from ..._base_client import AsyncPaginator, make_request_options
from ...types.project import Project
from ...types.organizations import (
    user_add_params,
    user_set_access_params,
    user_assign_role_params,
    user_add_to_project_params,
    user_query_projects_params,
)
from ...types.user_organization_role import UserOrganizationRole
from ...types.organizations.member_access import MemberAccess
from ...types.organizations.user_add_response import UserAddResponse
from ...types.organizations.user_list_members_response import UserListMembersResponse
from ...types.organizations.user_list_projects_response import UserListProjectsResponse

__all__ = ["UsersResource", "AsyncUsersResource"]


class UsersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> UsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llamacloud-admin-python#accessing-raw-response-data-eg-headers
        """
        return UsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llamacloud-admin-python#with_streaming_response
        """
        return UsersResourceWithStreamingResponse(self)

    def delete(
        self,
        member_user_id: str,
        *,
        organization_id: str,
        body: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove users from an organization.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not member_user_id:
            raise ValueError(f"Expected a non-empty value for `member_user_id` but received {member_user_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{member_user_id}",
                organization_id=organization_id,
                member_user_id=member_user_id,
            ),
            body=maybe_transform(body, Optional[SequenceNotStr[str]]),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def add(
        self,
        organization_id: str,
        *,
        body: Iterable[user_add_params.Body],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserAddResponse:
        """
        Add a user to an organization.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return self._put(
            path_template("/api/v1/organizations/{organization_id}/users", organization_id=organization_id),
            body=maybe_transform(body, Iterable[user_add_params.Body]),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserAddResponse,
        )

    @typing_extensions.deprecated(
        "Use `client.organizations.grants.create()` with an explicit role; it returns 409 if they already hold a project role (update that grant instead)"
    )
    def add_to_project(
        self,
        user_id: str,
        *,
        organization_id: str,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Add a user to a project.

        Deprecated: grant the member a project role with
        `POST /api/v2/organizations/{organization_id}/grants`, which takes the role
        explicitly. It returns 409 when they already hold a role on the project (change
        that grant with `PUT …/grants/{grant_id}`), 404 for someone not yet in the
        organization (add them first), and 400 for your own access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._put(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{user_id}/projects",
                organization_id=organization_id,
                user_id=user_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"project_id": project_id}, user_add_to_project_params.UserAddToProjectParams),
            ),
            cast_to=object,
        )

    @typing_extensions.deprecated(
        "Use `client.organizations.grants.update()` for a role they hold, `grants.create()` on a scope where they hold none, or `users.setAccess()` to replace everything they hold, project roles included"
    )
    def assign_role(
        self,
        path_organization_id: str,
        *,
        body_organization_id: str,
        role_id: str,
        user_id: str,
        project_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserOrganizationRole:
        """
        Assign a role to a user in an organization, optionally limited to some of its
        projects.

        Deprecated: to change one role, use
        `PUT /api/v2/organizations/{organization_id}/grants/{grant_id}` (or
        `POST …/grants` on a scope where they hold no role). To set everything a member
        holds, use `PUT …/users/{user_id}/access`, which replaces their project roles
        too, where this route with no `project_ids` kept them. Both take only `admin`
        and `viewer_v2`, and return 404 for someone with no access to the organization
        yet (add them first).

        Args:
          body_organization_id: The organization's ID.

          role_id: The role's ID.

          user_id: The user's ID.

          project_ids: Projects to limit the role to. Empty: organization-wide, per-project roles
              removed. Omitted: organization-wide, per-project roles kept.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not path_organization_id:
            raise ValueError(
                f"Expected a non-empty value for `path_organization_id` but received {path_organization_id!r}"
            )
        return self._put(
            path_template(
                "/api/v1/organizations/{path_organization_id}/users/roles", path_organization_id=path_organization_id
            ),
            body=maybe_transform(
                {
                    "body_organization_id": body_organization_id,
                    "role_id": role_id,
                    "user_id": user_id,
                    "project_ids": project_ids,
                },
                user_assign_role_params.UserAssignRoleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserOrganizationRole,
        )

    @typing_extensions.deprecated("deprecated")
    def list_members(
        self,
        organization_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserListMembersResponse:
        """Get all users in an organization.

        Requires a role on the organization, and
        rejects project-scoped API keys.

        Deprecated: use `GET /api/v2/organizations/{organization_id}/users`, which is
        paginated. This one collapses grants to members in memory after reading up to
        10,000 of them, so a large organization silently loses members.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return self._get(
            path_template("/api/v1/organizations/{organization_id}/users", organization_id=organization_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserListMembersResponse,
        )

    @typing_extensions.deprecated(
        "Use `client.organizations.users.queryProjects()`, which requires org admin; to list your own projects, use `client.projects.list()`"
    )
    def list_projects(
        self,
        user_id: str,
        *,
        organization_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserListProjectsResponse:
        """List all projects for a user in an organization.

        Requires org admin, and rejects
        project-scoped API keys.

        Deprecated: use
        `GET /api/v2/organizations/{organization_id}/users/{user_id}/projects`, which is
        paginated. To list your own projects, use `GET /api/v2/projects`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._get(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{user_id}/projects",
                organization_id=organization_id,
                user_id=user_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserListProjectsResponse,
        )

    def query_projects(
        self,
        user_id: str,
        *,
        organization_id: str,
        include_total: bool | Omit = omit,
        name: Optional[str] | Omit = omit,
        page_size: int | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPaginatedCursor[Project]:
        """
        List the projects a member of this organization can reach, newest first.

        Requires org admin, and rejects project-scoped API keys. To list your own
        projects, use `GET /api/v2/projects`.

        Args:
          include_total: Include `total_size`, the count of matching items. Adds latency, so leave it off
              unless you need it.

          name: Filter by an exact project name.

          page_size: Number of items per page

          page_token: Cursor from the previous page's `next_page_token`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v2/organizations/{organization_id}/users/{user_id}/projects",
                organization_id=organization_id,
                user_id=user_id,
            ),
            page=SyncPaginatedCursor[Project],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include_total": include_total,
                        "name": name,
                        "page_size": page_size,
                        "page_token": page_token,
                    },
                    user_query_projects_params.UserQueryProjectsParams,
                ),
            ),
            model=Project,
        )

    @typing_extensions.deprecated(
        "Find the grant with `client.organizations.grants.list()`, then call `grants.delete()`; deleting a member's last grant returns 409 (remove the member instead)"
    )
    def remove_from_project(
        self,
        project_id: str,
        *,
        organization_id: str,
        user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Remove a user from a project.

        Deprecated: find the member's grant on the project with
        `GET /api/v2/organizations/{organization_id}/grants?user_id=…&project_id=…`,
        then `DELETE …/grants/{grant_id}`. Deleting a member's last grant returns 409
        (remove the member instead), and your own grant returns 400.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        if not project_id:
            raise ValueError(f"Expected a non-empty value for `project_id` but received {project_id!r}")
        return self._delete(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{user_id}/projects/{project_id}",
                organization_id=organization_id,
                user_id=user_id,
                project_id=project_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=object,
        )

    def set_access(
        self,
        user_id: str,
        *,
        organization_id: str,
        organization_role: Optional[Literal["admin", "viewer_v2"]] | Omit = omit,
        project_roles: Iterable[user_set_access_params.ProjectRole] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemberAccess:
        """
        Set every role a member holds in the organization, replacing the ones they hold
        now.

        The changes apply together or not at all. Returns the member's grants
        afterwards. Needs the `admin` role on the organization: other members get 404,
        as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          organization_role: The member's role on the organization, which covers its projects as the role
              allows. Omit it to give project roles only.

          project_roles: The member's role on each project, beside any organization role.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._put(
            path_template(
                "/api/v2/organizations/{organization_id}/users/{user_id}/access",
                organization_id=organization_id,
                user_id=user_id,
            ),
            body=maybe_transform(
                {
                    "organization_role": organization_role,
                    "project_roles": project_roles,
                },
                user_set_access_params.UserSetAccessParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemberAccess,
        )


class AsyncUsersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncUsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llamacloud-admin-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llamacloud-admin-python#with_streaming_response
        """
        return AsyncUsersResourceWithStreamingResponse(self)

    async def delete(
        self,
        member_user_id: str,
        *,
        organization_id: str,
        body: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove users from an organization.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not member_user_id:
            raise ValueError(f"Expected a non-empty value for `member_user_id` but received {member_user_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{member_user_id}",
                organization_id=organization_id,
                member_user_id=member_user_id,
            ),
            body=await async_maybe_transform(body, Optional[SequenceNotStr[str]]),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def add(
        self,
        organization_id: str,
        *,
        body: Iterable[user_add_params.Body],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserAddResponse:
        """
        Add a user to an organization.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return await self._put(
            path_template("/api/v1/organizations/{organization_id}/users", organization_id=organization_id),
            body=await async_maybe_transform(body, Iterable[user_add_params.Body]),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserAddResponse,
        )

    @typing_extensions.deprecated(
        "Use `client.organizations.grants.create()` with an explicit role; it returns 409 if they already hold a project role (update that grant instead)"
    )
    async def add_to_project(
        self,
        user_id: str,
        *,
        organization_id: str,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Add a user to a project.

        Deprecated: grant the member a project role with
        `POST /api/v2/organizations/{organization_id}/grants`, which takes the role
        explicitly. It returns 409 when they already hold a role on the project (change
        that grant with `PUT …/grants/{grant_id}`), 404 for someone not yet in the
        organization (add them first), and 400 for your own access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._put(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{user_id}/projects",
                organization_id=organization_id,
                user_id=user_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"project_id": project_id}, user_add_to_project_params.UserAddToProjectParams
                ),
            ),
            cast_to=object,
        )

    @typing_extensions.deprecated(
        "Use `client.organizations.grants.update()` for a role they hold, `grants.create()` on a scope where they hold none, or `users.setAccess()` to replace everything they hold, project roles included"
    )
    async def assign_role(
        self,
        path_organization_id: str,
        *,
        body_organization_id: str,
        role_id: str,
        user_id: str,
        project_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserOrganizationRole:
        """
        Assign a role to a user in an organization, optionally limited to some of its
        projects.

        Deprecated: to change one role, use
        `PUT /api/v2/organizations/{organization_id}/grants/{grant_id}` (or
        `POST …/grants` on a scope where they hold no role). To set everything a member
        holds, use `PUT …/users/{user_id}/access`, which replaces their project roles
        too, where this route with no `project_ids` kept them. Both take only `admin`
        and `viewer_v2`, and return 404 for someone with no access to the organization
        yet (add them first).

        Args:
          body_organization_id: The organization's ID.

          role_id: The role's ID.

          user_id: The user's ID.

          project_ids: Projects to limit the role to. Empty: organization-wide, per-project roles
              removed. Omitted: organization-wide, per-project roles kept.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not path_organization_id:
            raise ValueError(
                f"Expected a non-empty value for `path_organization_id` but received {path_organization_id!r}"
            )
        return await self._put(
            path_template(
                "/api/v1/organizations/{path_organization_id}/users/roles", path_organization_id=path_organization_id
            ),
            body=await async_maybe_transform(
                {
                    "body_organization_id": body_organization_id,
                    "role_id": role_id,
                    "user_id": user_id,
                    "project_ids": project_ids,
                },
                user_assign_role_params.UserAssignRoleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserOrganizationRole,
        )

    @typing_extensions.deprecated("deprecated")
    async def list_members(
        self,
        organization_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserListMembersResponse:
        """Get all users in an organization.

        Requires a role on the organization, and
        rejects project-scoped API keys.

        Deprecated: use `GET /api/v2/organizations/{organization_id}/users`, which is
        paginated. This one collapses grants to members in memory after reading up to
        10,000 of them, so a large organization silently loses members.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return await self._get(
            path_template("/api/v1/organizations/{organization_id}/users", organization_id=organization_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserListMembersResponse,
        )

    @typing_extensions.deprecated(
        "Use `client.organizations.users.queryProjects()`, which requires org admin; to list your own projects, use `client.projects.list()`"
    )
    async def list_projects(
        self,
        user_id: str,
        *,
        organization_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserListProjectsResponse:
        """List all projects for a user in an organization.

        Requires org admin, and rejects
        project-scoped API keys.

        Deprecated: use
        `GET /api/v2/organizations/{organization_id}/users/{user_id}/projects`, which is
        paginated. To list your own projects, use `GET /api/v2/projects`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._get(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{user_id}/projects",
                organization_id=organization_id,
                user_id=user_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserListProjectsResponse,
        )

    def query_projects(
        self,
        user_id: str,
        *,
        organization_id: str,
        include_total: bool | Omit = omit,
        name: Optional[str] | Omit = omit,
        page_size: int | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Project, AsyncPaginatedCursor[Project]]:
        """
        List the projects a member of this organization can reach, newest first.

        Requires org admin, and rejects project-scoped API keys. To list your own
        projects, use `GET /api/v2/projects`.

        Args:
          include_total: Include `total_size`, the count of matching items. Adds latency, so leave it off
              unless you need it.

          name: Filter by an exact project name.

          page_size: Number of items per page

          page_token: Cursor from the previous page's `next_page_token`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v2/organizations/{organization_id}/users/{user_id}/projects",
                organization_id=organization_id,
                user_id=user_id,
            ),
            page=AsyncPaginatedCursor[Project],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include_total": include_total,
                        "name": name,
                        "page_size": page_size,
                        "page_token": page_token,
                    },
                    user_query_projects_params.UserQueryProjectsParams,
                ),
            ),
            model=Project,
        )

    @typing_extensions.deprecated(
        "Find the grant with `client.organizations.grants.list()`, then call `grants.delete()`; deleting a member's last grant returns 409 (remove the member instead)"
    )
    async def remove_from_project(
        self,
        project_id: str,
        *,
        organization_id: str,
        user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Remove a user from a project.

        Deprecated: find the member's grant on the project with
        `GET /api/v2/organizations/{organization_id}/grants?user_id=…&project_id=…`,
        then `DELETE …/grants/{grant_id}`. Deleting a member's last grant returns 409
        (remove the member instead), and your own grant returns 400.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        if not project_id:
            raise ValueError(f"Expected a non-empty value for `project_id` but received {project_id!r}")
        return await self._delete(
            path_template(
                "/api/v1/organizations/{organization_id}/users/{user_id}/projects/{project_id}",
                organization_id=organization_id,
                user_id=user_id,
                project_id=project_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=object,
        )

    async def set_access(
        self,
        user_id: str,
        *,
        organization_id: str,
        organization_role: Optional[Literal["admin", "viewer_v2"]] | Omit = omit,
        project_roles: Iterable[user_set_access_params.ProjectRole] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemberAccess:
        """
        Set every role a member holds in the organization, replacing the ones they hold
        now.

        The changes apply together or not at all. Returns the member's grants
        afterwards. Needs the `admin` role on the organization: other members get 404,
        as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          organization_role: The member's role on the organization, which covers its projects as the role
              allows. Omit it to give project roles only.

          project_roles: The member's role on each project, beside any organization role.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._put(
            path_template(
                "/api/v2/organizations/{organization_id}/users/{user_id}/access",
                organization_id=organization_id,
                user_id=user_id,
            ),
            body=await async_maybe_transform(
                {
                    "organization_role": organization_role,
                    "project_roles": project_roles,
                },
                user_set_access_params.UserSetAccessParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemberAccess,
        )


class UsersResourceWithRawResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.delete = to_raw_response_wrapper(
            users.delete,
        )
        self.add = to_raw_response_wrapper(
            users.add,
        )
        self.add_to_project = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                users.add_to_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.assign_role = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                users.assign_role,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_members = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                users.list_members,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_projects = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                users.list_projects,  # pyright: ignore[reportDeprecated],
            )
        )
        self.query_projects = to_raw_response_wrapper(
            users.query_projects,
        )
        self.remove_from_project = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                users.remove_from_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.set_access = to_raw_response_wrapper(
            users.set_access,
        )


class AsyncUsersResourceWithRawResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.delete = async_to_raw_response_wrapper(
            users.delete,
        )
        self.add = async_to_raw_response_wrapper(
            users.add,
        )
        self.add_to_project = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                users.add_to_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.assign_role = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                users.assign_role,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_members = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                users.list_members,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_projects = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                users.list_projects,  # pyright: ignore[reportDeprecated],
            )
        )
        self.query_projects = async_to_raw_response_wrapper(
            users.query_projects,
        )
        self.remove_from_project = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                users.remove_from_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.set_access = async_to_raw_response_wrapper(
            users.set_access,
        )


class UsersResourceWithStreamingResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.delete = to_streamed_response_wrapper(
            users.delete,
        )
        self.add = to_streamed_response_wrapper(
            users.add,
        )
        self.add_to_project = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                users.add_to_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.assign_role = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                users.assign_role,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_members = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                users.list_members,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_projects = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                users.list_projects,  # pyright: ignore[reportDeprecated],
            )
        )
        self.query_projects = to_streamed_response_wrapper(
            users.query_projects,
        )
        self.remove_from_project = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                users.remove_from_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.set_access = to_streamed_response_wrapper(
            users.set_access,
        )


class AsyncUsersResourceWithStreamingResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.delete = async_to_streamed_response_wrapper(
            users.delete,
        )
        self.add = async_to_streamed_response_wrapper(
            users.add,
        )
        self.add_to_project = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                users.add_to_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.assign_role = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                users.assign_role,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_members = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                users.list_members,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_projects = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                users.list_projects,  # pyright: ignore[reportDeprecated],
            )
        )
        self.query_projects = async_to_streamed_response_wrapper(
            users.query_projects,
        )
        self.remove_from_project = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                users.remove_from_project,  # pyright: ignore[reportDeprecated],
            )
        )
        self.set_access = async_to_streamed_response_wrapper(
            users.set_access,
        )
