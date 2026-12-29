# csskitracker

Ski tracking application

<!-- cs-template:begin (this block is owned by cs-project-template: do not edit; the rest of the file is the project's) -->
## Getting started

Requires Python 3.11 or newer, Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
./setup.sh                    # Windows: .\setup.ps1
source .venv/bin/activate     # Windows: .\.venv\Scripts\Activate.ps1
```

`setup.sh` creates `.venv`, installs the project with its development tools and csorchestrator, and installs the
pre-commit hooks. It installs with uv, which is faster than pip and keeps each package once on the disk for all the
projects. Without uv: `./setup.sh --pip` (Windows: `.\setup.ps1 -Pip`).

Another csorchestrator than the pinned one: `./setup.sh --csorchestrator=<tag, branch or folder of a local clone>`
(Windows: `.\setup.ps1 -CsOrchestrator <...>`).

The recipe, `csSkiTracker_project.py`, says what is built and released. The GitHub workflow is generated from it, by a
pre-commit hook at every commit.

```bash
csorchestrator run            # builds it here
csorchestrator gui            # the same from a window
```

For everything else (part of a build, work on a library, change the recipe, make a release) refer to the csorchestrator
[documentation](https://cscosine.github.io/csorchestrator/) and [README](https://github.com/cscosine/csorchestrator#readme).

Checks and tests:

```bash
pre-commit run --all-files
pytest                        # --run-all: every test, as CI; --run=<marker>: an opt-in group (tests/conftest.py)
```

The shared files (setup, checks, CI, agent rules) come from
[cs-project-template](https://github.com/cscosine/cs-project-template); to bring them to its latest version, on a
branch: `copier update --defaults`.

## Working in VS Code

```bash
./open-code.sh [filter]       # Windows: .\open-code.ps1 [filter]
```

It opens VS Code on a build made by `csorchestrator run`; the filter, a part of its name (`gcc`),
chooses among several. For the first time in a window, the tests and the debugger refer to
[Working in VS Code](https://github.com/cscosine/cs-project-template/blob/main/docs/vscode.md).
<!-- cs-template:end -->

## Download

**[The latest release](https://github.com/cscosine/csSkiTracker/releases/latest)**, ready to run: its page starts with a link
per system (Windows, Ubuntu, macOS). Extract the archive, then run `bin/skiTrackerApp` (`bin\skiTrackerApp.exe` on Windows).

On macOS 14.4 or newer, before 26: the macOS 15 one. The same application built by the other compilers and generators is
in the folded table below the links; the builds of a system are equivalent. Every release:
[Releases](https://github.com/cscosine/csSkiTracker/releases).

Linux: `install-system-packages.sh`, in the archive, installs the system packages the application needs; the `README.md`
beside it says how, and the command to do it by hand.

The builds are not signed yet, so Windows and macOS warn the first time:

- **Windows** (SmartScreen, "Windows protected your PC"): before extracting, right-click the `.zip` → Properties →
  *Unblock*; or, at the warning, *More info* → *Run anyway*.
- **macOS** (Gatekeeper): after extracting, in Terminal `xattr -dr com.apple.quarantine <extracted folder>`; or run it
  once, then System Settings → Privacy & Security → *Open Anyway*.

## Building

The recipe, [`csSkiTracker_project.py`](csSkiTracker_project.py), is written with csorchestrator; the GitHub workflow
([`.github/workflows/csSkiTracker.yml`](.github/workflows/csSkiTracker.yml)) is generated from it.

```bash
csorchestrator --recipe csSkiTracker_project.py describe         # what each step does
csorchestrator --recipe csSkiTracker_project.py run              # the variants of this machine (--compiler gcc: one compiler)
csorchestrator --recipe csSkiTracker_project.py run -p smoke     # start the deployment, extracted from its archive
csorchestrator --recipe csSkiTracker_project.py generate github  # the workflow, after a change of the recipe
```

The libraries come prebuilt from the releases of third_party_base_libs, csfoundation, csoptimization
and csqt6. A run stops first, with the command to install them, when packages of Ubuntu are missing.

The version is in `pyproject.toml` and, the same, in `CMakeLists.txt`. The tag `v<version>-rc1` builds every variant and
publishes a pre-release; `v<version>`, on the same commit, publishes the files of the last candidate as the final release.

## Smoke run

```bash
<deployment>/bin/skiTrackerApp --smoke <deployment>/data/sample_data.std
```

Starts the application on the data file and, after a while, checks that every OpenGL view got its OpenGL context: prints
`smoke: ok, ...` with the version of OpenGL and ends with exit code 0, else 1. CI runs it on the deployment extracted from
its archive, and wants OpenGL 4.1 or later.

## Sample data

`datasets/sample_data.std` is a short recording of a skier (points tracked in two views), given for this project and
free to use with it.

## Licenses

csSkiTracker is released under the [MIT License](LICENSE). The deployments of the releases also contain, or are built with:

- **Qt 6.12** ([source](https://download.qt.io/official_releases/qt/6.12/), built by
  [csqt6](https://github.com/cscosine/csqt6) without the GPL-only modules): [LGPL v3](https://www.gnu.org/licenses/lgpl-3.0.html),
  as separate shared libraries that can be replaced.
- **Eigen** ([source](https://gitlab.com/libeigen/eigen)): [MPL 2.0](https://www.mozilla.org/MPL/2.0/), unmodified, header-only.
- The libraries of [csfoundation](https://github.com/cscosine/csfoundation) and the third-party libraries of
  [third_party_base_libs](https://github.com/cscosine/third_party_base_libs) (fmt, cpptrace, libassert, magic_enum,
  ...: MIT and similar permissive licenses).
- Windows: the Visual C++ runtime DLLs, redistributed under the Microsoft Visual Studio redistribution terms.
- Linux: the system libraries that `install-system-packages.sh` installs from Ubuntu (not shipped).

Every deployment has a `licenses/` folder ([licenses/](licenses/)) with the notices and the license texts;
[licenses/THIRD-PARTY-NOTICES.md](licenses/THIRD-PARTY-NOTICES.md) is the list. When a dependency changes, update it.
