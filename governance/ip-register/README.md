# IP and knowledge-asset register data model

**Status:** initial CSV data model for review. **Created:** 2026-12-31.  
**Repository:** Product Engineering Lab.  
**Purpose:** provide a traceable, spreadsheet-ready data model for knowledge assets, IP ownership, provenance, licensing and supporting evidence.

## Design basis

This data model adapts the UK Government's Knowledge Asset Register template and adds linked registers for IP rights, contributors, AI provenance, agreements and evidence. The original Government workbook is a starting point, not a mandatory form for this private project.

The model deliberately distinguishes:

- **Primary legislation:** legal framework whose provisions may apply depending on the facts.
- **Government guidance/framework:** official recommendations and good practice, not automatically law.
- **Government organisational requirements:** requirements scoped to a named public-sector organisation or system.
- **Official registers:** authoritative lookup services for registered rights.
- **Internal governance controls:** controls adopted by this project.
- **Technical implementation controls:** mechanisms such as hashes selected to support integrity and traceability.

A field-to-source rationale is maintained in `field-requirements-map.csv`. Source metadata and applicability notes are in `sources.csv`.

## Files

| File | Purpose |
|---|---|
| `knowledge-assets.csv` | Main asset inventory, seeded from the existing `docs/ip-register.md` working register |
| `field-requirements-map.csv` | Field-by-field rationale, source IDs, authority class and applicability |
| `sources.csv` | Government guidance, legislation and official register source catalogue |
| `ownership-contributions.csv` | Contributor, authorship, inventorship and ownership evidence |
| `ai-provenance.csv` | AI provider/model/input/output and human review provenance |
| `licences-agreements.csv` | Licence-in/out, assignment, NDA, contractor and collaboration terms |
| `ip-rights.csv` | Registered and unregistered rights, jurisdiction, register and renewal tracking |
| `evidence-records.csv` | Evidence catalogue, verification, location, access class and optional content hash |
| `controlled-vocabularies.csv` | Initial controlled values for authority, verification, ownership and access classification |

## Relationship model

- `knowledge-assets.asset_id` is the primary key for an asset.
- `ownership-contributions.csv`, `ai-provenance.csv`, `licences-agreements.csv`, `ip-rights.csv` and `evidence-records.csv` link to assets using `asset_id`.
- `sources.csv`, `field-requirements-map.csv` and `controlled-vocabularies.csv` are reference tables and do not use `asset_id`.
- `evidence_id`, `agreement_id`, `right_record_id`, `contribution_id` and `ai_event_id` are stable record identifiers to be allocated when records are created.
- `field-requirements-map.source_ids` refers to `sources.source_id`.

The CSV files are the canonical structured inputs for a future XLSX workbook. Do not maintain competing hand-edited copies of the same data in multiple spreadsheets.

## Public repository safety boundary

This repository is public. **Do not commit** actual confidential prompts, unpublished invention disclosures, source code not approved for publication, customer data, personal data, executed confidential agreements, trade secrets, private legal advice or credentials.

For AI provenance, store safe metadata and references here. Keep raw prompts, outputs and logs in an appropriately access-controlled location. A content hash or opaque evidence ID may be recorded here where safe. A hash does not prove authorship, ownership, creation date or truth.

Do not put a prompt or output into this repository merely because a government framework recommends logging it. Choose storage, access and retention based on business need, confidentiality, provider terms and applicable data-protection requirements.

## Authority and legal-status rules

1. A GOV.UK publication is not automatically a legal obligation.
2. The Rose Book states that its recommendations should not be interpreted as additional rules and is focused on government organisations within its scope.
3. Cabinet Office MER 4.5 is expressly conditional: store inputs, outputs and model versions **where required by the business case**. It is not a universal statutory requirement for private businesses.
4. The Generative AI Framework recommends logging model inputs and outputs; this is recorded as government framework guidance, not legislation.
5. Applicable legislation is listed for legal context only. This workbook does not decide whether a right subsists, who owns it, whether a work is protected, or whether an activity infringes another party's rights.
6. An internal register is not an official registration and does not itself create, transfer or prove an IP right.

## Status semantics

Use explicit values such as `unverified`, `owner_asserted_unverified` and `third_party_owned`. Do not turn missing evidence into a positive ownership conclusion. Record who reviewed a material assertion, when, and which evidence supports it.

## Future workbook assembly

A future XLSX generator should:
- import each CSV as a separate worksheet;
- preserve stable IDs and foreign-key references;
- validate required columns, unique IDs and controlled values;
- apply filters, frozen header rows, date formats and data validation;
- generate a source/requirement mapping worksheet;
- avoid embedding restricted evidence or raw AI logs;
- report validation failures rather than silently correcting data.

## Important limitation

This is an operational governance template, not legal advice, a chain-of-title opinion, freedom-to-operate assessment or official IP register. Obtain qualified advice for ownership disputes, patentability, infringement, licensing and commercial exploitation.
