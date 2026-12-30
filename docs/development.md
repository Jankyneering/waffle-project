# Umbrella development guide

Use `waffle-project` to work with the firmware and WebUI together. Component
repositories keep their own issues, branches, tests, and releases.

## Clone and update

Clone all components and nested dependencies:

```bash
git clone --recursive https://github.com/Jankyneering/waffle-project.git
cd waffle-project
```

Initialize missing submodules in an existing checkout:

```bash
git submodule update --init --recursive
```

Initialize only firmware and WebUI:

```bash
git submodule update --init --recursive Waffle_sw Waffle-WebUI
```

After you pull a new umbrella revision, run the same update command. This
checks out the gitlinks recorded by that revision.

To update only the software submodules to `main` while preserving recorded
nested pins, use:

```bash
git submodule update --init Waffle_sw Waffle-WebUI
for sm in Waffle_sw Waffle-WebUI; do
  git -C "$sm" fetch origin main
  git -C "$sm" checkout --detach origin/main
  git -C "$sm" submodule update --init --recursive
done
```

This changes the checked-out software revisions. It does not update `Waffle_hw`
or move nested dependencies to their remote heads. Review the resulting gitlink
changes before you commit them.

## Component quick starts

| Task | Guide |
|------|-------|
| Build and flash firmware on macOS or Linux | [Waffle_sw development](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/development.md) |
| Convenience Windows firmware build | [Waffle_sw Windows section](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/development.md#windows-build-setup) |
| Run the WebUI locally | [Waffle-WebUI development](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/development.md) |
| Build the WebUI container | [Waffle-WebUI container section](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/development.md#build-and-run-the-container) |
| Use the pager display and buttons | [Pager user guide](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/user-guide.md) |
| Configure and update with a browser | [WebUI user guide](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/user-guide.md) |

Run component commands from the corresponding submodule directory:

```bash
cd Waffle_sw
python3 tests/host/run_tests.py
```

```bash
cd ../Waffle-WebUI
python3 tests/host/run_tests.py
```

Use `py -3` instead of `python3` in Windows PowerShell. Activate the firmware
Python environment before running its tests or PlatformIO commands.

Run the umbrella documentation checks from the umbrella root:

```bash
python3 -m unittest discover -s tests -v
```

These checks use the Python standard library. They validate local links,
required guides, workflow safety, the hardware-scope exclusion, and the
unchanged license block. Workflow shell-syntax checks also use Bash when it is
available; the test is skipped otherwise.

## Branches and revisions

`Waffle_sw` uses `main` for stable releases, `dev` for nightly integration, and
feature branches for alpha builds. `Waffle-WebUI` uses `main` for Release HTML
and `dev` for Nightly HTML. The repositories are independent. A component push
does not immediately change the other component or the umbrella checkout. The
scheduled workflow can open a gitlink-update PR.

The umbrella records exact submodule commits. Inspect them with:

```bash
git submodule status
```

Review manual gitlink updates deliberately. Do not assume that a recursive
pull updates submodules to their latest remote commits.

## Automatic software submodule updates

The [software submodule workflow](../.github/workflows/update-submodules.yml)
updates only `Waffle_sw` and `Waffle-WebUI` to their `main` branches. Nested
dependencies stay at the pins recorded by those component commits. `Waffle_hw`
is not initialized or changed.

When the gitlinks change and no automated update PR is open, the workflow
commits a timestamped branch and opens a PR. It skips no-op runs and skips PR
creation while an automated update PR is already open. It never pushes `main`
or auto-merges. Review component changes and CI before merging.

The schedule runs daily at 04:23 UTC. GitHub discovers scheduled workflows only
on the default branch, so scheduled runs start after this workflow merges to
`main`. You can also dispatch it manually from the Actions tab.

## UI documentation renders

The pager screenshots are generated from the real `UIHandler.cpp` and `u8g2`
sources. The renderer drives the real button handlers and captures the real
framebuffer. Dynamic values are labeled example fixtures.

See the [renderer guide](https://github.com/Jankyneering/Waffle_sw/blob/main/tools/ui_docs/README.md)
for dependencies, regeneration, source hashes, and verification limits. The
images are host renders, not hardware photographs.

## Scope and verification

Host tests do not replace firmware builds, container builds, browser tests,
WebSerial tests, or pager-hardware tests. Windows instructions are labeled when
repository automation does not verify them. `Waffle_hw` is not changed by this
update or by the software-submodule workflow.
