# IP and knowledge-asset register

**Status:** initial CSV data model with reproducible Excel output. **Created:** 2026-12-31.  
**Repository:** Product Engineering Lab.  
**Purpose:** provide a traceable, accessible register for knowledge assets, IP ownership, provenance, licensing and supporting evidence.

## Start here: plain-English guide

Think of this as a set of linked registers, not one giant spreadsheet:

| Register | Plain-English question |
|---|---|
| Knowledge Assets | What do we have? |
| Ownership & Contributions | Who created or contributed to it, and under what relationship? |
| AI Provenance | Was AI used, which system was involved, and what human review took place? |
| Licences & Agreements | What are we permitted or required to do? |
| IP Rights | Which rights, applications or registrations may be relevant, in which territory? |
| Evidence Records | What evidence supports each important statement? |
| Sources | Which official or internal sources inform the register? |
| Field Requirements | Why does each field exist, and how strong is its authority? |
| Controlled Vocabularies | Which terms should be used consistently? |

**Important:** a populated record is not a verified ownership claim. An unverified status means supporting evidence has not yet been checked. A blank linked register means information has not yet been recorded, not that no rights or agreements exist.

## Design basis

This data model adapts the UK Government's Knowledge Asset Register template and adds linked registers for IP rights, contributors, AI provenance, agreements and evidence. The Government workbook is a starting point, not a mandatory form for this private project.

The model distinguishes primary legislation, government guidance, public-sector organisational requirements, official registers, internal governance controls and technical implementation controls. A field-to-source rationale is maintained in the field-requirements-map.csv file; source metadata and applicability notes are in sources.csv.

## Files and relationships

| File | Purpose |
|---|---|
| knowledge-assets.csv | Main asset inventory |
| field-requirements-map.csv | Field-by-field rationale, source IDs, authority class and applicability |
| sources.csv | Government guidance, legislation and official register source catalogue |
| ownership-contributions.csv | Contributor, authorship, inventorship and ownership evidence |
| ai-provenance.csv | AI provider/model/input/output and human review provenance |
| licences-agreements.csv | Licence-in/out, assignment, NDA, contractor and collaboration terms |
| ip-rights.csv | Rights, jurisdiction, official register and renewal tracking |
| evidence-records.csv | Evidence catalogue, verification, location, access class and optional content hash |
| controlled-vocabularies.csv | Initial controlled values |

The main asset ID is the parent key. The five operational ledgers link to it using asset_id. Field mappings refer to sources.source_id. Stable record identifiers must not be reused or silently renumbered.

The CSV files are the canonical structured inputs. Do not maintain competing hand-edited copies in multiple spreadsheets.

## Generate the Excel workbook

The workbook is designed for technical and non-technical reviewers. It includes a Start Here guide, dashboard, plain-English sheet descriptions, readable column labels, filters, frozen headers, wrapped text, status prompts and a build manifest with input hashes.

### Run locally (Windows PowerShell)

From the repository root:

    py -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r governance/ip-register/requirements.txt
    python governance/ip-register/generate_workbook.py --check
    python governance/ip-register/generate_workbook.py

The generated file is governance/ip-register/IP-Knowledge-Asset-Register.xlsx.

On macOS/Linux, activate the environment with source .venv/bin/activate and use python3 if needed.

### Regeneration rules

1. Edit CSV files, not the generated workbook.
2. Run --check first. It checks required files, headers, unique IDs, asset references and source references.
3. Generate only after validation passes.
4. Open and review the workbook before sharing.
5. Commit the canonical CSV change and generated workbook together when appropriate.

The generator fails on detected structural/reference errors. It does not silently repair data, infer missing facts or make legal assessments.

### GitHub Actions automation

The workflow at .github/workflows/ip-register-workbook.yml runs when a register CSV, generator or dependency file changes on main. It can also be run manually from the repository Actions tab using **Build IP knowledge-asset workbook → Run workflow**.

It validates the CSVs, generates the workbook and commits the updated XLSX to this directory. The workflow requires Actions permissions that allow its token to write repository contents. Check **Settings → Actions → General → Workflow permissions → Read and write permissions**. If branch protection blocks bot pushes, adapt the workflow to open a pull request rather than weakening branch protection.

The workflow only watches canonical inputs and generator files. Its own XLSX commit does not match those path filters, avoiding a regeneration loop.

## OpenCode skill and Google Agent Skills compatibility

The project skill is at .opencode/skills/ip-register-workbook/SKILL.md.

OpenCode discovers project skills from .opencode/skills/<skill-id>/SKILL.md. Start OpenCode from the repository root and refer to @ip-register-workbook or ask it to load the skill.

The skill uses the open Agent Skills structure: YAML frontmatter with name and description, followed by task instructions and optional supporting resources. This is the portable format used by Google's Gemini CLI and Google Labs skill collections. OpenCode adds its own discovery location and reads the same core format. There is no separate Google-only SKILL.md syntax that should replace the open standard.

**Compatibility distinction:** file format and discovery path are different things. OpenCode discovers .opencode/skills; Gemini CLI supports .gemini/skills and the shared .agents/skills alias; Google Labs Jules skills are organised in a catalogue under skills/. The same skill folder can be copied or linked into the other tool's supported discovery location. Do not assume .opencode/ alone makes Jules or Gemini discover it.

References:
- [Agent Skills open specification](https://agentskills.io/specification)
- [OpenCode skills documentation](https://opencode.ai/docs/skills)
- [Gemini CLI skills documentation](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md)
- [Google Labs Jules skills repository](https://github.com/google-labs-code/jules-skills)

### Example OpenCode request

> Use @ip-register-workbook. Review the current CSV registers, validate them, regenerate the Excel workbook, and explain any errors or evidence gaps in plain English. Do not invent missing data or change legal classifications without asking.

OpenCode still needs local filesystem and terminal permissions to read and run the project files.

## Public repository safety boundary

This repository is public. Do not commit confidential prompts, unpublished invention disclosures, source code not approved for publication, customer data, personal data, executed confidential agreements, trade secrets, private legal advice or credentials.

For AI provenance, store safe metadata and references here. Keep raw prompts, outputs and logs in approved access-controlled storage. A content hash or opaque evidence ID may be recorded here where safe. A hash does not prove authorship, ownership, creation date or truth.

Do not put a prompt or output into this repository merely because a government framework recommends logging it. Choose storage, access and retention based on business need, confidentiality, provider terms and applicable data-protection requirements.

## Authority and legal-status rules

1. A GOV.UK publication is not automatically a legal obligation.
2. The Rose Book states that its recommendations should not be interpreted as additional rules and is focused on government organisations within its scope.
3. Cabinet Office MER 4.5 is conditional: store inputs, outputs and model versions where required by the business case. It is not a universal statutory requirement for private businesses.
4. The Generative AI Framework recommends logging model inputs and outputs; this is government framework guidance, not legislation.
5. Applicable legislation is listed for legal context only. This workbook does not decide whether a right subsists, who owns it, whether a work is protected or whether an activity infringes another party's rights.
6. An internal register is not an official registration and does not itself create, transfer or prove an IP right.

## Status semantics

Use explicit values such as unverified, owner_asserted_unverified and third_party_owned. Do not turn missing evidence into a positive ownership conclusion. Record who reviewed a material assertion, when, and which evidence supports it.

## Important limitation

This is an operational governance template, not legal advice, a chain-of-title opinion, freedom-to-operate assessment or official IP register. Obtain qualified advice for ownership disputes, patentability, infringement, licensing and commercial exploitation.
