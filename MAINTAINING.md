# Maintaining Claude-Docs-Skill

## How it updates

GitHub runs `.github/workflows/skill.yml` every Monday at 05:41 UTC, and whenever you start it by hand (**Actions > Update skill > Run workflow**, on `main`).

It downloads the current pages, builds the skill and compares it with the newest tag. If the skill would be the same apart from its date, nothing happens. Otherwise it makes:

- **a commit** on `main` with the new `skill/` and `build.json`;
- **a tag** with the date, such as `2027-01-08`, or `2027-01-08.2` for a second build on one day. It holds the finished skill, so a version stays available whatever happens to the websites. Never move or delete one;
- **a release** with the `.skill` file, packaged from the tag, and its checksum.

The commit and the release list the new, changed and removed pages.

Every tag gets a release. To remove one for good, delete the tag too.

## Files

| File | Job |
|---|---|
| `build.py` | Downloads, cleans, indexes, checks and packs |
| `exclude.txt` | What is left out. New pages are included unless a rule covers them. |
| `SKILL.template.md` | The instructions the agent gets. If you add or exclude whole subjects, correct the "Left out of this copy" line there and the list in the README. |
| `ci.py` | Compares, commits and tags, then pushes and releases |
| `.github/workflows/`, `.forgejo/workflows/` | The same job for GitHub and for Forgejo hosts |
| `skill/`, `build.json` | Output. Written by CI; changes made by hand are overwritten by the next build. |

## First-time setup on GitHub

1. Create the repository and push `main`.
2. Turn on **Settings > Enable release immutability** (Releases section). It only covers releases made afterwards.
3. Run the workflow by hand once.

Description:

> Claude Code and Claude app documentation as an offline skill. Rebuilt when the docs change, with every version kept.

Topics: `claude`, `claude-code`, `claude-skills`, `agent-skills`, `skills`, `documentation`, `offline-documentation`, `llm`, `ai`

Don't add a rule that blocks direct pushes to `main`. It would block the workflow too.

## Another host

On a Forgejo host such as Codeberg, enable **Actions** for the repository and push `main` and the tags: `git push <remote> main --tags`. Each pushed tag becomes a release there, with the same file. The two `runs-on` labels in `.forgejo/workflows/skill.yml` are Codeberg's; change them for another host.

To build there instead of on GitHub, set the repository variable `PRIMARY` to `true` there and to `false` on GitHub. Only one host may build, or their histories split.

## When the workflow fails

Nothing is published from a failed build, and the next run tries again.

| Message | Do |
|---|---|
| `N pages could not be downloaded` | Run it again later. |
| `an index lists far fewer pages than it should`, `the help center index has no English part`, `the Claude Code changelog has changed its format` | The website changed its format. Fix `build.py`. |
| `N pages came back as website code` | The website has a problem or moved. Open one of the pages it names. |
| `points at the wrong place` | A bug in `build.py` that new docs brought out. Fix it. |
| `more than N files`, `more than N bytes` | The docs have grown past a limit. Exclude more in `exclude.txt`. |
| `this run is on the branch X` | Start it again on `main`. |
| `HTTP 4xx` or `5xx` from `/releases` | The commit and tag are safe. Run it again; it finishes the release. |

`WARNING: exclude.txt matches nothing with ...` doesn't stop a build. The page or group was renamed or removed. Check with `python3 build.py --list` whether it came back under a new name.

GitHub stops scheduled workflows in public repositories after 60 days without activity. The docs normally change every week, which prevents that. If it happens, enable the workflow again under **Actions**.

## Changing the project

1. Get the commits CI made: `git pull --ff-only`.
2. Change `build.py`, `ci.py`, `exclude.txt` or `SKILL.template.md`, and check with `python3 build.py`.
3. Push, then run the workflow by hand. If the skill differs, it is published.

Keep these as they are:

- `NAME` in `build.py`: an installed skill is replaced by its name. If it changes, updating adds a second skill instead.
- The index gives every place twice, as lines and as character position, because agents have different tools. The build checks that both point at the same text.
- The step that builds gets no token.
- Actions are pinned to a commit. When you update one, change the commit and the version comment together, in both workflow files.
