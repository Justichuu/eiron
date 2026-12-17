# Changelog

Every notable change to this project, newest first, written for the people who use it, not a list of commits.
Format: Keep a Changelog 2.0.0 (keepachangelog.com/en/2.0.0). Versions: ChuuVersion, tags invented in U's naming: up to 8 faces of 1, 0 and u with a dot (u.1.0u, 1u10.01uu).
Stages: experimental, staging (waiting for a Review yes), stable (HEAD at a version tag); manifests keep their formats.
A release moves everything under Unreleased to `## [VERSION] - YYYY-MM-DD`; empty sections are left out.
Each entry carries its tag: [W] witnessed, naming the run that showed it; [R] reasoned; [A] asserted.
Not checked says what was not, and the one thing that would settle it.

## [Unreleased]

### Changed

- 2026-12-17: Tests for answer parsing, sorting, the command line, and a check that the committed paper and page match the build. A workflow runs the tests on Linux and Windows. [W] local run, 17 passed; the workflow has not run yet.
- 2026-12-14: README says who this is for, what it needs, its limits and how to run the tests, and lists two more files in the layout. [R]

### Fixed

- 2026-12-17: `ask` accepts `Y`, `N` and `U` in any case, and asks again on any other answer instead of stopping with an error after the last question. [W] piped run before and after.
- 2026-12-14: README says there are ten questions, not eleven. [R]
- 2026-12-14: README, paper and page say a lie and verbal irony differ by one answer when a real meaning can be recovered underneath. The paper no longer calls this the only such place in the table. [R]
- 2026-12-14: README and engine notes say an unknown answer leaves a kind undecided only when no other answer rules it out. [R]
- 2026-12-14: Page footer names both source tables, and the page script comment says what the agreement test runs. [R]
- 2026-12-14: README and table notes no longer say everything else is generated from the table. [R]

### Not checked

- No command was run on 2026-12-14: no tests, no build. `index.html` and `IRON-PAPER.md` were edited by hand to match the generator. Running `python -m eiron build` and finding no diff would settle it.
