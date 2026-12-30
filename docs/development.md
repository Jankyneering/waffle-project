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

To follow the remote default branches instead, use:

```bash
git submodule update --remote --recursive
```

That command changes the checked-out submodule revisions. Review the resulting
gitlink changes before you commit them.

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

These checks use only the Python standard library. They validate local links,
required guides, the hardware-scope exclusion, and the unchanged license block.

## Branches and revisions

`Waffle_sw` uses `main` for stable releases, `dev` for nightly integration, and
feature branches for alpha builds. `Waffle-WebUI` uses `main` for Release HTML
and `dev` for Nightly HTML. The repositories are independent. A change to one
does not automatically change the other or the umbrella gitlinks.

The umbrella records exact submodule commits. Inspect them with:

```bash
git submodule status
```

Review and commit gitlink updates deliberately. Do not assume that a recursive
pull updates submodules to their latest remote commits.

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
documentation update.
