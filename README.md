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

csorchestrator, with its GUI and TUI: `setup.sh` installs the pinned version (next). Another one:
`./setup.sh --csorchestrator=<tag or branch>`; a local clone, editable: `./setup.sh --csorchestrator=../csorchestrator`
(Windows: `.\setup.ps1 -CsOrchestrator <...>`).

The recipe, `csSkiTracker_project.py`, says what is built and released. It runs here, and the GitHub workflow is
generated from it (a pre-commit hook does it at every commit):

```bash
csorchestrator --recipe csSkiTracker_project.py describe         # its steps and profiles
csorchestrator --recipe csSkiTracker_project.py run              # the variants of this machine (--variant gcc: one compiler)
csorchestrator --recipe csSkiTracker_project.py gui              # the same from a window (tui: in the terminal)
csorchestrator --recipe csSkiTracker_project.py generate github  # the workflow, after a change of the recipe
```

In VS Code, "Tasks: Run Task": check out everything, check out and build, build, open the GUI.

Generated files, never edited by hand:

| Path | Made by | |
|---|---|---|
| `.github/workflows/csSkiTracker.yml` | `generate github` | Edit the recipe, then regenerate |
| `.github/workflows/csSkiTracker-retry.yml` | the same command | Runs again the jobs GitHub had no runner for |
| `_csw/` *(git-ignored)* | a local run | Sources, builds, installs, releases; `csorchestrator --recipe csSkiTracker_project.py clean all` deletes it |

Checks and tests:

```bash
pre-commit run --all-files
pytest                        # --run-all: every test, as CI; --run=<marker>: an opt-in group (tests/conftest.py)
```

The shared files (setup, checks, CI, agent rules) come from
[cs-project-template](https://github.com/cscosine/cs-project-template); to bring them to its latest version, on a
branch: `copier update --defaults`.

## Working in VS Code

`./open-code.sh [filter]` (Windows: `.\open-code.ps1 [filter]`) opens VS Code with the venv active. When the project has
C++ sources of its own (a `CMakeLists.txt` and a `csCMakeProjectSetup.json`), it attaches the window to one of their
builds, made by a local run of the recipe (`csorchestrator --recipe csSkiTracker_project.py run`); before the first build it opens a
Python-only window. Without C++ sources it opens the folder.
The filter is a part of the build folder name or of the compiler (`gcc`, `clang`, `msvc`, `clang-cl`),
needed when there are several builds.

The script writes a **workspace file** for the chosen build, `<build>/csSkiTracker.code-workspace`, and opens it
(not the folder): it holds the build's settings (build folder, configurations, IntelliSense, debugger). The window title
shows `csSkiTracker - <build>`. To come back: run the script again, or File > Open Recent and pick that
workspace. Opening the folder itself (`code .`) gives a window without the build: CMake Tools would ask for a kit and
configure a new build of its own. Each build has its own workspace file and window, so gcc and clang can be open side
by side. The builds are found from the csCMake layout of `csCMakeProjectSetup.json`; CMake is the one that made the
build (its path is in the build's `CMakeCache.txt`).

Needs VS Code with its `code` command on the PATH (the Linux packages and the Windows installer add it; otherwise the
script says which file to open by hand) and, on Linux, gdb to debug.

The first time in a window (VS Code remembers it):

1. CMake Tools asks "Select a kit": pick **`[Unspecified]`**, the build keeps its own compiler. CMake Tools then
   configures (Output, CMake).
2. Linux: clangd asks to install itself, or to disable the other IntelliSense: yes. Windows (Visual Studio builds):
   nothing to do, IntelliSense comes from CMake Tools.

Every day:

- The configuration (those of the build) and Build (F7): the status bar.
- Tests: the Testing view (Catch2: one entry per test case), run or debug one.
- The launch target (status bar): Run and Debug, "Debug the launch target" (F5, it builds first); with Catch2 also
  "Debug the launch target (Catch2 test spec)" (a test name or a `[tag]`).
- Install (for the next libraries, the deployments): command palette, "CMake: Install".
<!-- cs-template:end -->

## Download

Release v0.1.4, ready to run: extract the archive, then run `bin/skiTrackerApp` (`bin\skiTrackerApp.exe` on Windows).
Every release: [Releases](https://github.com/cscosine/csSkiTracker/releases).

### Default release

Built with MSVC 2022 (Windows), gcc (Ubuntu), Apple Clang with Ninja Multi-Config (macOS).

| Platform | Download |
|---|---|
| Windows 10 / 11 | [x64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-windows-v10-x64-generic-msvc-default-msvc2022-app-Release.zip) |
| Ubuntu 22.04 | [x64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu22.04-x64-generic-gcc-default-ninjamulticonfig-app-Release.tar.gz) · [arm64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu22.04-arm64-generic-gcc-default-ninja-app-Release.tar.gz) |
| Ubuntu 24.04 | [x64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu24.04-x64-generic-gcc-default-ninjamulticonfig-app-Release.tar.gz) · [arm64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu24.04-arm64-generic-gcc-default-ninja-app-Release.tar.gz) |
| Ubuntu 26.04 | [x64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu26.04-x64-generic-gcc-default-ninjamulticonfig-app-Release.tar.gz) · [arm64](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu26.04-arm64-generic-gcc-default-ninja-app-Release.tar.gz) |
| macOS 14.4 or newer | [Apple Silicon](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-macos-macos15-arm64-generic-appleclang-default-ninjamulticonfig-app-Release.tar.gz) |

Linux: the archive lists the system packages the application needs in `system-requirements.txt` (one `apt install`
line).

The builds are not signed yet, so Windows and macOS warn the first time:

- **Windows** (SmartScreen, "Windows protected your PC"): before extracting, right-click the `.zip` → Properties →
  *Unblock*; or, at the warning, *More info* → *Run anyway*.
- **macOS** (Gatekeeper): after extracting, in Terminal `xattr -dr com.apple.quarantine <extracted folder>`; or run it
  once, then System Settings → Privacy & Security → *Open Anyway*.

### Alternative versions

The same application built with the other compilers and generators of CI; the builds of a platform are
equivalent.

| Windows x64 | MSVC | clang-cl |
|---|---|---|
| Visual Studio 2022 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-windows-v10-x64-generic-msvc-default-msvc2022-app-Release.zip) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-windows-v10-x64-generic-msvcclang-default-msvc2022-app-Release.zip) |
| Visual Studio 2026 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-windows-v10-x64-generic-msvc-default-msvc2026-app-Release.zip) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-windows-v10-x64-generic-msvcclang-default-msvc2026-app-Release.zip) |

| Ubuntu | gcc | clang |
|---|---|---|
| 22.04 x64 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu22.04-x64-generic-gcc-default-ninjamulticonfig-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu22.04-x64-generic-clang-default-ninjamulticonfig-app-Release.tar.gz) |
| 22.04 arm64 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu22.04-arm64-generic-gcc-default-ninja-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu22.04-arm64-generic-clang-default-ninja-app-Release.tar.gz) |
| 24.04 x64 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu24.04-x64-generic-gcc-default-ninjamulticonfig-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu24.04-x64-generic-clang-default-ninjamulticonfig-app-Release.tar.gz) |
| 24.04 arm64 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu24.04-arm64-generic-gcc-default-ninja-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu24.04-arm64-generic-clang-default-ninja-app-Release.tar.gz) |
| 26.04 x64 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu26.04-x64-generic-gcc-default-ninjamulticonfig-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu26.04-x64-generic-clang-default-ninjamulticonfig-app-Release.tar.gz) |
| 26.04 arm64 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu26.04-arm64-generic-gcc-default-ninja-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-linux-ubuntu26.04-arm64-generic-clang-default-ninja-app-Release.tar.gz) |

| macOS arm64 (runs from 14.4) | Ninja Multi-Config | Xcode |
|---|---|---|
| built on macOS 15 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-macos-macos15-arm64-generic-appleclang-default-ninjamulticonfig-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-macos-macos15-arm64-generic-appleclang-default-xcode-app-Release.tar.gz) |
| built on macOS 26 | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-macos-macos26-arm64-generic-appleclang-default-ninjamulticonfig-app-Release.tar.gz) | [⬇](https://github.com/cscosine/csSkiTracker/releases/download/v0.1.4/csSkiTracker-0.1.4-csv1-macos-macos26-arm64-generic-appleclang-default-xcode-app-Release.tar.gz) |

## Building

The recipe, [`csSkiTracker_project.py`](csSkiTracker_project.py), is written with csorchestrator 1.0; the GitHub workflow
([`.github/workflows/csSkiTracker.yml`](.github/workflows/csSkiTracker.yml)) is generated from it.

```bash
csorchestrator --recipe csSkiTracker_project.py describe         # what each step does
csorchestrator --recipe csSkiTracker_project.py run              # the variants of this machine (--variant gcc: one compiler)
csorchestrator --recipe csSkiTracker_project.py run -p smoke     # start the deployment, extracted from its archive
csorchestrator --recipe csSkiTracker_project.py generate github  # the workflow, after a change of the recipe
```

The libraries come prebuilt from the releases of third_party_base_libs, csfoundation, csoptimization
and csqt6. A run stops first, with the command to install them, when packages of Ubuntu are missing.

The version is in `pyproject.toml` and, the same, in `CMakeLists.txt`. The tag `v<version>-rc1` builds every variant and
publishes a pre-release; `v<version>`, on the same commit, publishes the files of the last candidate as the final release.

## Smoke run

```bash
<deployment>/bin/skiTrackerApp --smoke <deployment>/data/frame_data_bolshunov.std
```

Starts the application on the data file and, after a while, checks that every OpenGL view got its OpenGL context: prints
`smoke: ok, ...` with the version of OpenGL and ends with exit code 0, else 1. CI runs it on the deployment extracted from
its archive, and wants OpenGL 4.1 or later.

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
- Linux: the system libraries listed in `system-requirements.txt` (installed from Ubuntu, not shipped).

The archives do not include the license texts of these components yet; a `licenses/` folder in every deployment is
planned.
