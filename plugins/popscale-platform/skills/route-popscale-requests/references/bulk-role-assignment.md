# Assign roles to several people

Use this workflow only when live capabilities expose
`admin_membership_role_units_add_bulk`. Otherwise explain the limitation before
offering individual assignments. Keep [single-assignment safeguards](role-assignment.md)
and the [shared approval contract](product-actions.md).

Resolve the complete requested population through paginated administration
reads. Retain membership UUIDs and explicit role/unit pairs. A current site must
be unambiguous and verified; never choose all own units or guess a primary site.
Report unresolved identities/sites separately, without silently dropping people
or substituting role labels. Follow live batch/payload bounds.

Prepare with one stable command UUID and the explicit rows. Inspect the saved
named review: every person, email, role, unit, complete role-owned permissions,
company/descendant effects, learning assignments, session consequences, blocked
rows and already-correct assignments. Preserve unrelated roles, own affiliations,
tier and direct grants.
Show the unchanged server review link. The human chooses rows and approves
exactly that subset in Popscale; chat consent cannot approve it.

Approval accepts a durable job which continues without returning to chat.
Never call generic `product_action_execute` for this batch or replace it with
individual mutations. Read the original action for its returned job identity;
use `admin_role_assignment_job_get` to follow it. Action success or queued work
is not completed assignment. Report per-person succeeded, already-correct,
failed and requires-review outcomes, and counts for the selected subset.

Verify each successful/already-correct row's native committed receipt against
its frozen preview using the single-assignment method. Labels or aggregate
access never replace exact role/unit/source proof. Report missing evidence as
unverified. Unselected and blocked rows must not execute.
Respect disclosed self-last processing/sign-out; invalidated authority requires
fresh review for remaining failed-row retries.
If sign-out blocks polling, report unverified completion and reopen the saved
human review; never replay.

After interruption inspect the same job. `admin_role_assignment_job_retry`
retries only its eligible failed rows under unchanged approved scope; do not
resubmit successful rows or the whole population. Changed relevant authority,
person placement, role policy or unit scope requires fresh review. Respect
rejection/revocation. Accepted work may outlive proposal expiry; that never
authorizes different recipients, effects or stale permissions.
