# waffle-project

More than an open source POCSAG pager

## Projects

| Component | Contents | Guides |
|-----------|----------|--------|
| [Waffle_hw](Waffle_hw) | Pager hardware and related documentation | — |
| [Waffle_sw](https://github.com/Jankyneering/Waffle_sw) | Pager firmware and firmware releases | [Development](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/development.md) · [Pager UI](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/user-guide.md) · [Reference](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/reference.md) |
| [Waffle-WebUI](https://github.com/Jankyneering/Waffle-WebUI) | WebSerial HTML, Python server, container, and tests | [Development](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/development.md) · [WebUI guide](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/user-guide.md) · [Container](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docker/webui/README.md) |

## Clone the project

Clone all declared submodules, including nested submodules:

```bash
git clone --recursive https://github.com/Jankyneering/waffle-project.git
cd waffle-project
```

Update an existing checkout with:

```bash
git submodule update --init --recursive
```

Initialize only firmware and WebUI with:

```bash
git submodule update --init --recursive Waffle_sw Waffle-WebUI
```

The firmware also declares the nested `u8g2` submodule. Recursive initialization
is required for firmware builds and for the code-generated UI renderer.

Inspect the revisions selected by the current umbrella checkout with:

```bash
git submodule status
```

The [software submodule workflow](.github/workflows/update-submodules.yml) runs
daily and on demand. It opens a PR when `Waffle_sw` or `Waffle-WebUI` advances
on `main`. Nested dependencies stay at their recorded pins, and `Waffle_hw` is
unchanged. The workflow never pushes `main` or auto-merges.

## Quick starts

- **Firmware:** follow the [Waffle_sw development guide](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/development.md)
  for macOS, Linux, and convenience Windows build steps.
- **WebUI:** follow the [Waffle-WebUI development guide](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/development.md)
  for local server, tests, and container commands on macOS, Linux, and Windows.
- **Submodule workflow:** see the [umbrella development guide](docs/development.md).

## User guides

- [Pager display and buttons](https://github.com/Jankyneering/Waffle_sw/blob/main/docs/user-guide.md),
  including screenshots generated from the real `UIHandler` and `u8g2` code.
- [WebUI configuration and updates](https://github.com/Jankyneering/Waffle-WebUI/blob/main/docs/user-guide.md).

## Acknowledgements & License

Made with ❤️, lots of ☕️, and lack of 🛌

Hardware & Documentation published under CreativeCommons BY-SA 4.0

[![Creative Commons License](https://i.creativecommons.org/l/by-sa/4.0/88x31.png)](http://creativecommons.org/licenses/by-sa/4.0/)
[Creative Commons Attribution-ShareAlike 4.0 International License](LICENSE).

Software published under GNU AGPLv3

[![License: AGPL v3](https://www.gnu.org/graphics/agplv3-155x51.png)](https://www.gnu.org/licenses/agpl-3.0.en.html)
[GNU AGPLv3](LICENSE.software)
