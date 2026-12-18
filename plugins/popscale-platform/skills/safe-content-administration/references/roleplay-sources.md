# Existing Roleplay sources

Distinguish links. Label each approval `review_url` with document, version,
exact action (approve or publish), and remaining execution and selection steps.
Neither action changes saved selections.

Read `content_detail` for the intended Roleplay. Compare saved
`fields.knowledge_source_status.sources` (fallback
`fields.knowledge_context.knowledge_assets`) with eligible `knowledge_assets_list`
results. Verify each saved ID/version, title, approval and hash via
`knowledge_asset_version_detail`. Missing Library access leaves these checks
unverified. Show names and versions kept, added, updated or explicitly removed.
Distinguish `available_version` from the saved `version`.

Offer the unchanged `fields.knowledge_source_picker_url` when returned.
Explain that opening changes nothing. Name the Roleplay and tell the user to
select and save in Popscale. Without a link, describe its Knowledge tab.
Never invent links or write selections through `content_update`.

After saving, recheck company and reread the same Roleplay. Verify exact IDs
and versions before confirming. Report differences. Only claim assessment use
when `evaluation_status` is `verified` and `evaluation_version` matches the
saved `version`. Report older versions and pending or failed work. With missing
evidence, say “Use unverified”. Offer review and targeted regeneration of affected parts
under separate authority, then verify again.
