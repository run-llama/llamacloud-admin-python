# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = [
    "UsageAndPlan",
    "Plan",
    "PlanLimits",
    "PlanCurrentBillingPeriod",
    "PlanPaymentFailure",
    "PlanRecurringCredit",
    "PlanRecurringCreditCreditType",
    "Usage",
    "UsageActiveFreeCreditsUsage",
]


class PlanLimits(BaseModel):
    allow_pay_as_you_go: bool
    """Whether usage is allowed after credit grants are exhausted"""

    max_concurrent_index_jobs: Optional[int] = None

    max_concurrent_parse_jobs_other: Optional[int] = None

    max_concurrent_parse_jobs_premium: Optional[int] = None

    max_data_sinks: Optional[int] = None

    max_data_sources: Optional[int] = None

    max_embedding_models: Optional[int] = None

    max_extraction_agents: Optional[int] = None

    max_extraction_jobs: Optional[int] = None

    max_extraction_runs: Optional[int] = None

    max_files_per_index: Optional[int] = None

    max_indexes: Optional[int] = None

    max_monthly_invoice_total_usd: Optional[int] = None

    max_organizations: Optional[int] = None

    max_pages_per_index: Optional[int] = None

    max_projects: Optional[int] = None

    max_published_agents: Optional[int] = None

    max_report_agent_sessions: Optional[int] = None

    max_users: Optional[int] = None

    mfa_enabled: bool

    sso_enabled: bool

    subscription_cost_usd: int

    max_directories: Optional[int] = None

    max_directory_files_per_directory: Optional[int] = None

    max_directory_ingest_files: Optional[int] = None

    max_directory_sync_plan_actions: Optional[int] = None

    spending_soft_alerts_usd_cents: Optional[List[int]] = None
    """The amount of USD cents at which a soft alert should be triggered"""


class PlanCurrentBillingPeriod(BaseModel):
    """The current billing period"""

    end_date: datetime

    start_date: datetime


class PlanPaymentFailure(BaseModel):
    """One active payment failure on the organization's record."""

    failed_at: datetime
    """When the failure was recorded, in UTC"""

    invoice_id: Optional[str] = None
    """The Stripe invoice whose payment failed. Null when the record has none."""

    invoice_type: Optional[Literal["overage", "subscription", "unknown"]] = None
    """
    What the invoice bills: usage past the credit balance (`overage`), the plan's
    fee (`subscription`), or `unknown` when the record doesn't say.
    """


class PlanRecurringCreditCreditType(BaseModel):
    id: str

    name: str


class PlanRecurringCredit(BaseModel):
    credit_amount: int

    credit_type: PlanRecurringCreditCreditType

    name: str

    priority: float

    product_id: str
    """The ID of the product in Metronome used to represent the credit grant"""

    rollover_fraction: float
    """
    The fraction of the credit that will roll over to the next period, between 0 and
    1
    """

    periods_duration: Optional[float] = None
    """How many billing periods the credit grant will last for"""


class Plan(BaseModel):
    can_view_statistics: bool
    """Whether this plan tier may access the organization Statistics dashboard.

    Mirrors the backend statistics_plans() allow-list so the frontend does not
    duplicate the plan set.
    """

    limits: PlanLimits

    name: Literal[
        "enterprise",
        "enterprise_contract",
        "enterprise_poc",
        "free",
        "free_contract",
        "free_v1",
        "free_v2",
        "llama_parse",
        "payg_v1",
        "pro",
        "pro_v1",
        "pro_v2",
        "sales_led_v1",
        "starter_v1",
        "starter_v2",
        "unknown",
        "yc_deal_v1",
    ]

    plan_frequency: Literal["ANNUAL", "MONTHLY", "QUARTERLY"]

    id: Optional[str] = None
    """The ID of the plan in Metronome"""

    credit_pack_rate_usd_cents_per_1k: Optional[float] = None
    """
    US cents per 1,000 credits this organization pays for credit packs and
    auto-reloads now. Null when the plan buys no credits (Enterprise).
    """

    current_billing_period: Optional[PlanCurrentBillingPeriod] = None
    """The current billing period"""

    ending_before: Optional[datetime] = None
    """The date the plan ends on"""

    failure_count: Optional[int] = None
    """The number of payment failures for this organization"""

    is_credit_pack_tax_added: Optional[bool] = None
    """
    Whether credit packs and auto-reloads that this organization buys now cost the
    applicable sales tax on top of credit_pack_rate_usd_cents_per_1k.
    """

    is_fallback: Optional[bool] = None
    """
    Whether the organization's plan failed to load; if so, the other fields hold the
    default plan.
    """

    is_payment_failed: Optional[bool] = None
    """Whether the organization has a failed payment that requires support contact"""

    payment_failures: Optional[List[PlanPaymentFailure]] = None
    """
    The newest active payment failures, newest first, at most 10; failure_count
    counts all of them. Only set when requested with include=payment_failures.
    """

    recurring_credits: Optional[List[PlanRecurringCredit]] = None

    starting_on: Optional[datetime] = None
    """The date the plan starts on"""


class UsageActiveFreeCreditsUsage(BaseModel):
    expires_at: datetime

    grant_name: str

    remaining_balance: int

    starting_balance: int


class Usage(BaseModel):
    """Account usage totals shown alongside the plan."""

    active_alerts: Optional[
        List[
            Literal[
                "auto_reload_cap_reached",
                "auto_reload_failed",
                "configured_spend_limit_exceeded",
                "free_credits_exhausted",
                "has_spending_alert",
                "internal_spending_alert",
                "low_balance",
                "plan_spend_limit_exceeded",
                "plan_spend_limit_soft_alert",
            ]
        ]
    ] = None

    active_free_credits_usage: Optional[List[UsageActiveFreeCreditsUsage]] = None

    current_invoice_total_usd_cents: Optional[int] = None

    pro_upgrade_offer_eligible: Optional[bool] = None
    """Whether upgrading to Pro now would earn the one-time Pro bonus credits.

    Only computed when requested with include=offers.
    """

    total_users: Optional[int] = None
    """Distinct users and pending invites with access to the organization.

    Only computed when requested with include=user_counts.
    """


class UsageAndPlan(BaseModel):
    plan: Plan

    usage: Usage
    """Account usage totals shown alongside the plan."""
