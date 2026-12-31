---
name: ip-register-workbook
description: Maintain, validate and generate the Product Engineering Lab IP and knowledge-asset register from canonical CSV files. Use when editing register data, reviewing ownership or AI provenance records, generating the Excel workbook, checking traceability, or explaining the register to non-technical stakeholders.
license: UNLICENSED
compatibility: opencode
metadata:
  standard: agentskills.io
  workflow: governance
---

# IP Register and Workbook Maintainer

## Purpose
Maintain the IP and knowledge-asset register as a traceable governance system. CSV files in governance/ip-register/ are canonical. The XLSX workbook is a generated, human-friendly view, never a competing source of truth.

## Use when
- Adding or updating an asset, contribution, AI event, agreement, right, evidence item or source.
- Validating identifiers and cross-register references.
- Generating or improving the Excel workbook.
- Explaining register status, evidence gaps or next actions to non-technical readers.

## Do not use when
- Giving a legal opinion, deciding inventorship, confirming ownership, assessing infringement or freedom to operate.
- Publishing confidential prompts, outputs, source code, customer data, personal data, trade secrets, unpublished inventions, confidential agreements or privileged legal advice.
- Inferring ownership because an asset appears in this repository or because a hash exists.

## Required context
Before changing data, read the register README, relevant CSVs, field-requirements-map.csv and sources.csv. Do not invent columns, IDs, source references, paths or legal requirements. If the schema changes, update the field mapping and README in the same change.

## Operating rules
1. Preserve stable IDs. Never silently renumber, reuse or fabricate IDs.
2. Distinguish creator, author, inventor, contributor, applicant, proprietor, licensee and legal owner.
3. Use cautious statuses such as unverified, not_assessed or needs_review until evidence has been reviewed.
4. Separate legislation, government guidance, public-sector organisational requirements, official registers, template-derived fields and internal controls.
5. Government guidance is not automatically law. Check scope, applicability, date and exact wording.
6. A hash can help detect later file changes. It does not prove authorship, ownership, creation date or truth.
7. Keep restricted evidence outside this public repository. Store safe references and access classifications only.
8. Preserve CSV encoding, quoting, column order and semicolon-delimited source IDs.
9. Explain gaps in plain English. Never conceal missing information with a plausible guess.

## Standard workflow

### Inspect
- Check branch and working-tree status.
- Read the register README and relevant CSVs.
- Identify affected IDs, linked records and source mappings.
- Classify the task as data correction, schema change, workbook presentation change or legal question.

### Plan and update
- Explain files to be changed and downstream effects.
- Edit canonical CSVs, not the generated workbook.
- Update field-requirements-map.csv for new fields and sources.csv for new source IDs.
- Ask before deleting records, changing stable IDs, changing rights status or legal classifications.

### Validate and generate
From the repository root, run:

    python -m pip install -r governance/ip-register/requirements.txt
    python governance/ip-register/generate_workbook.py --check
    python governance/ip-register/generate_workbook.py

Review governance/ip-register/IP-Knowledge-Asset-Register.xlsx. Do not hand-edit it. Fix validation failures at source and rerun.

### Review
- Every populated register row has a unique stable identifier.
- Child records refer to existing asset IDs.
- Field mappings refer to existing source IDs.
- Empty registers remain empty; do not invent records.
- Workbook sheets, filters, frozen headers and build manifest are present.
- No confidential content has been introduced.
- README describes the changes and reproduction steps.

### Report
Summarise changed files, validation results, workbook path and remaining evidence gaps. Distinguish structural validation from human, legal or commercial review.

## Human approval boundaries
- Ask before changing the meaning of a rights status, ownership assertion, legal classification or source authority.
- Ask before deleting records or changing stable identifiers.
- Ask before committing or pushing unless repository publication was explicitly requested.
- Never claim Diana, a lawyer, government body or rights holder approved the register without explicit evidence.
- A successful generator run validates structure and references only. It does not prove legal conclusions or register completeness.

## Non-technical explanation
Explain the tabs as linked lists: Knowledge Assets means what exists; Ownership & Contributions means who contributed; AI Provenance means how AI-assisted work was produced and reviewed; Licences & Agreements means what people are allowed or required to do; IP Rights means which rights may apply; Evidence Records means what supports important statements; Sources and Field Requirements explain why each field is present.

An unverified status means evidence has not been checked. An empty register does not mean no rights exist. The workbook is a management aid, not a certificate of ownership.
