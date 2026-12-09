# Chimera recipes: shareable analysis work

Status: concept for discussion, not an implemented format or execution API.

## Purpose

Chimera ARC should make accumulated analysis work transferable. An agent often discovers a useful technique, writes a small tool, finds how to operate a backend, or learns which evidence and constraints are needed for a task. A recipe captures that work in a form another agent or person can inspect, reuse, adapt, and improve in another compatible project.

Recipes are a core direction for Chimera alongside project integration and operational state. They complement ARC's representation and provenance: a recipe explains and packages a way of obtaining or using evidence; ARC stores and exposes the resulting observations, claims, relations, and their provenance.

## What a recipe might capture

- The problem it addresses, intended result, supported inputs, platforms, formats, prerequisites, and applicability checks.
- An ordered or conditional workflow: tools and ARC Bridges to use, configuration, expected inputs and outputs, and how to identify partial success, failure, and unsupported cases.
- An agent handoff: relevant discoveries, investigation steps, assumptions, open questions, decision points, and instructions to inspect evidence. These are attributed knowledge or hypotheses, not automatically verified facts.
- Reusable artifacts: scripts, backend adapters, schemas, tests, examples, references, or instructions for installing separately distributed tools. A recipe may describe a workflow that requires a human or agent rather than an executable script.
- Evidence of where the technique came from and how it was validated: versions, hashes, sample coverage, known failure cases, confidence and limitations. Results from one build or game must not be silently treated as facts about another.

This list describes potential capabilities, not a required schema. A recipe should be useful for both small single-purpose analyses and larger project-level workflows without forcing every project to contain every artifact.

## Relationship to ARC Bridge

ARC should provide a small, well-documented Bridge contract so an agent can turn a tool's output into source-attributed ARC observations without learning or writing the storage schema. Starter templates, a test harness, examples, and clear diagnostics are candidates for making Bridge creation easy. A Bridge can be packaged or referenced by a recipe; a recipe can also combine existing Bridges or contain investigation guidance. They are separate concepts: a recipe is not required for every Bridge, and a recipe need not define a new Bridge.

## Sharing and provenance

A transferable recipe should identify its version, dependencies and applicable environment; distinguish reusable procedure from results specific to a particular input; and preserve where its statements and artifacts came from. A recipient should be able to inspect limitations and adapt paths and configuration before use. Recipe evolution should preserve the history or lineage needed to understand what changed, while allowing local experiments and later sharing.

Project inputs, extracted game content, credentials, local paths and private analysis can be separate from a shareable recipe. The packaging and export workflow must let an author choose what to include, so sharing a technique does not implicitly copy a project's data. Tool and agent contributions should be attributable where known.

Recipes may reference executable tools or agent instructions. Importing or inspecting one should not itself execute its payload; the eventual execution model, permissions and trust decisions remain to be designed.

## Illustrative scenario

An agent develops an IL2CPP table discovery technique. A recipe could package the reusable scanner and Bridge, the supported binary and metadata formats, test fixtures, commands and failure diagnostics, plus a short account of why an earlier approach failed. Running it on another game would produce new source-attributed ARC observations; the previous game's candidate addresses would not become facts about the new game.

## Open decisions

Recipe format and location; whether `.chimera` stores recipe data, references, execution state, or a combination; identifiers and versioning; dependency installation; portable execution; trust and permissions; sharing and discovery; handling private inputs; validation and compatibility; and the division between recipe, Bridge, agent guidance, and ARC evidence remain open. No particular file format, plugin mechanism, registry, or agent framework is assumed.
