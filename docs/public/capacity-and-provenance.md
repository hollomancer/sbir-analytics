# Capacity and provenance

**Audience:** Outside readers, reviewers, and contributors who need to know who
makes this work and what data it uses.

This page states in what capacity this work is done, what its names mean, and
what inputs it accepts. It applies to every path in the repository.

## Capacity

This repository is a personal project of its maintainer. It is not the work
product of a government agency. No agency sponsors, funds, directs, reviews, or
approves it. Nothing here states the position of an agency.

## Names and personas

An agency name in a path or title identifies the public document or dataset
that a study examines. For example, `sba-annual-report` refers to the published
SBA Annual Report as a source. It does not identify a sponsor, a customer, or a
requester.

Specs use a user-story format, such as "As an SBIR program manager, I want…".
These personas are hypothetical readers that the
[spec template](../../specs/REQUIREMENTS_TEMPLATE.md) asks each spec to name.
They are not requirements from an agency, an office, or a person.

A `Prepared for:` or `Audience:` line at the top of a page names the readers the
page is written for. It does not mean that those readers or their agencies asked
for the work.

"Approved evidence" is a label from this repository's own review process, as
the [evidence-status guide](evidence-status.md) defines it. It does not mean
that an agency approved, adopted, or endorsed a result.

## Inputs

The repository accepts public sources, with one exception for paid API output.
Each public input must have a public download location and a hash in its source
manifest. Any member of the public must be able to retrieve the same bytes.

Do not add data that comes from employment, credentials, agreements, or other
non-public access. This rule also covers data that is derived from such access.

### Exception: paid API output

A study may use output from a paid API whose terms do not allow
redistribution. Examples are web search results and language model replies.
This exception applies to every path in the repository. Each such input must
meet these conditions:

1. The requests that the study sends use public information only.
2. The output stays out of the repository. Nobody commits or publishes it.
3. The study's tracked manifest records the provider and the date and time
   (UTC) of each pull.
4. The study states that a reader without the stored output cannot rerun that
   step.

### Studies that do not meet these rules yet

Two existing studies do not yet meet these rules. Both are exploratory, and
neither supports a citable number.

- `sbir-ma-dated-signal-study` uses an SBIR.gov CSV that was acquired
  privately. The repository does not hold its bytes. The paid API exception
  does not cover it.
- `ma-discovery-recall` uses paid search and language model output. Its
  manifests name the search provider and the model, but not the language model's
  API provider. They do not yet record the time of each pull. So it does not
  meet condition 3.

## Outputs that name firms

Some outputs name firms. These outputs come from public records and from the
declared rules of one analysis. Some analyses score or order records for
review. For example, transition scoring orders award and contract pairs by how
plausibly the contract is follow-on work. The score is not a probability. These
scores do not rate or rank firms on merit. They are not an endorsement, or a finding about eligibility or
compliance.

These outputs are not made to select firms for awards, visits, meetings, or
other official attention. A person who uses them for that purpose does so on
that person's own authority.

## Contributions

The [contribution guide](../../CONTRIBUTING.md#capacity-and-data-provenance)
states the capacity and provenance rules for each contribution.
