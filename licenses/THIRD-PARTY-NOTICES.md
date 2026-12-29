# csSkiTracker: licenses and third-party notices

**csSkiTracker** — <https://github.com/cscosine/csSkiTracker> — is released under the MIT License (`LICENSE` in this
folder). Its deployments contain, or are built with, the components below. This folder (`licenses/` of a deployment)
holds their notices and license texts (`texts/`).

| Component | Version | License | In the deployment | Notices |
|---|---|---|---|---|
| [Qt](https://www.qt.io) | 6.12.0 | LGPL-3.0-only | shared libraries and plugins | `Qt-third-party-notices.md`, `texts/LGPL-3.0-only.txt`, `texts/GPL-3.0-only.txt` |
| [Eigen](https://eigen.tuxfamily.org) | 5.0.1 | MPL-2.0 | in the executable (header-only) | `texts/MPL-2.0.txt` |
| [CLI11](https://github.com/CLIUtils/CLI11) | 2.7.2 | BSD-3-Clause | in the executable (header-only) | `CLI11-LICENSE.txt` |
| [csfoundation](https://github.com/cscosine/csfoundation): csCore, csLie, csCamera, csVisOpenGL | 0.1.0 | MIT | in the executable | `cscosine-LICENSE.txt` |
| [csoptimization](https://github.com/cscosine/csoptimization): csNelson, csBlockMatrix | 0.1.0 | MIT | in the executable | `cscosine-LICENSE.txt` |
| [libassert](https://github.com/jeremy-rifkin/libassert) | 2.2.1 | MIT | linked with csCore | `libassert-LICENSE.txt` |
| [cpptrace](https://github.com/jeremy-rifkin/cpptrace) | 1.0.4 | MIT | linked with libassert | `cpptrace-LICENSE.txt` |
| [libdwarf](https://github.com/davea42/libdwarf-code) (Linux, macOS) | 2.1.0 | LGPL-2.1-only | linked with cpptrace | `libdwarf-COPYING.txt`, `libdwarf-LIBDWARFCOPYRIGHT.txt`, `texts/LGPL-2.1-only.txt` |
| [zstd](https://github.com/facebook/zstd) (Linux, macOS) | 1.6.0 | BSD-3-Clause | linked with libdwarf | `zstd-LICENSE.txt` |
| Visual C++ runtime (Windows) | MSVC | Microsoft Visual Studio redistribution terms | shared libraries | — |

The libraries linked with csCore are static, for its assertions: the linker keeps only the code used, which can be none.

On Linux the deployment also needs libraries of the system, not shipped (`install-system-packages.sh`).

## Qt (LGPL-3.0)

csSkiTracker uses Qt under the GNU Lesser General Public License version 3 (`texts/LGPL-3.0-only.txt`, which
supplements the GNU General Public License version 3, `texts/GPL-3.0-only.txt`). Qt is shipped as separate shared
libraries and plugins, unmodified, so they can be replaced with another build of Qt 6.12.0 or a later Qt 6: copy its
libraries and plugins over the ones of the deployment (on macOS, sign the application again).

- **Source**: Qt 6.12.0, the tag `v6.12.0` of <https://code.qt.io/qt/qt5.git> (also
  <https://download.qt.io/official_releases/qt/6.12/6.12.0/>), built without changes by
  [csqt6](https://github.com/cscosine/csqt6), whose README lists the modules and the configure options.
- **Third-party code inside Qt**: `Qt-third-party-notices.md`, generated from the SBOM of the Qt packages by
  [csImgTracker's script](https://github.com/cscosine/csImgTracker/blob/main/licenses/generate_qt_notices.py) (the two
  applications ship the same Qt libraries and plugins).

## libdwarf (LGPL-2.1, Linux and macOS)

libdwarf is linked statically (by cpptrace, for the stack traces of libassert). The GNU Lesser General Public License
version 2.1 (`texts/LGPL-2.1-only.txt`) allows it with the source of the application: the source of csSkiTracker is at
<https://github.com/cscosine/csSkiTracker> (MIT), with the instructions to build it (README), so it can be rebuilt and
relinked with a modified libdwarf. The source of libdwarf 2.1.0:
<https://github.com/davea42/libdwarf-code/releases/tag/v2.1.0>.

## Eigen (MPL-2.0)

Eigen 5.0.1, unmodified, header-only, under the Mozilla Public License 2.0 (`texts/MPL-2.0.txt`); its source:
<https://gitlab.com/libeigen/eigen/-/tree/5.0.1>.
