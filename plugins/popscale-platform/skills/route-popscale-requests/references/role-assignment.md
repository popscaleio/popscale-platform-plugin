# Assign a role on selected units

Use authenticated `popscale-platform` and the [shared contract](product-actions.md).
Roles, responsibility units, affiliations and permission sources are distinct;
public Docs and aggregate access prove none of them.

## Select and review

1. Check company/authority/tools through `current_user` and `capabilities`.
   Resolve the person with `admin_user_list` / `admin_user_get`; retain the
   membership UUID. Read `admin_membership_organization_get`,
   `admin_business_role_list`, `admin_unit_list` and, when needed,
   `admin_unit_get`. Complete pagination and resolve ambiguity; never guess IDs
   or responsibility from all own units.
2. `admin_membership_role_units_add` takes `membership_id`, stable `command_id`
   and nonempty `business_roles` containing explicit `role_id`/nonempty
   `unit_ids`. Follow live bounds. Units must be the person's current own units;
   missing affiliation needs a separately authorized workflow. Add exact pairs,
   preserving other roles/scopes, tier, own units and direct sources. Never
   substitute manual grants.
3. Inspect saved `role_assignment_review` v1. Show person, roles/units, complete
   added/retained unit/company sources, per-role counts, capabilities,
   descendants and policy versions. Review sources separately from
   `effective_access_changes`: direct access may hide net gains, including
   company permissions. Disclose session invalidation/self sign-out. Roles
   without configured permissions grant none.
4. Present the unchanged review link for exact human approval. Chat yes,
   booleans and host confirmations cannot approve it. Read `product_action_get`;
   call `product_action_execute` only under current approval/`next_step`.
   Preserve command/payload on uncertainty; changed authority/policy/scope or
   expiry requires fresh review.

## Verify the committed assignment

Approval/`succeeded` alone is insufficient. Committed
`result.role_assignment_verification` must have version 1, `verified=true`, the
selected membership and every requested role. Require
`company_authority_confirmed=true`, `unit_scope_confirmed=true` and
`unit_scope_complete=true`. Match `requested_unit_ids` exactly; persisted
`unit_ids` must include them and earlier scope. Check returned `scope_unit_ids`,
never infer scopes from capabilities.

Require `permission_sources_complete=true`; match every reviewed source's role,
unit/company scope, capabilities, descendants and accepted/effective versions.
Retained source IDs must match; null added preview IDs need committed IDs.
Direct/aggregate access and confirmation flags never replace role-source or
live company-binding proof, even with zero net gains. Empty complete sources
are valid only without configured sources. Verify preservation fields; report
missing/inconsistent evidence as unverified.

The native transaction captures/verifies this receipt. A fresh membership read
is supplementary, not required after approved connection invalidation. Describe
assignment and permission effects separately.

## Legacy tool and unavailable capability

`admin_membership_business_roles_set` adds legacy labels without confirming
role-unit scope/permissions; removals may retire role-owned access. Honor live
host restrictions, including additions-only. Never substitute it for full
assignment. If the full tool/proof is unavailable, explain and offer organization
administration, without bypass through another tool/browser.
