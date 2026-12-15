#!/usr/bin/env python3
"""csSkiTracker on csorchestrator 1.0: the application built for every platform against the releases of the libraries,
and its deployment, ready to run.

    csorchestrator --recipe csSkiTracker_project.py describe
    csorchestrator --recipe csSkiTracker_project.py run
    csorchestrator --recipe csSkiTracker_project.py generate github
"""

import tomllib
from pathlib import Path

from csorchestrator.api.project import Project, standard_profiles
from csorchestrator.api.recipe import Recipe
from csorchestrator.backends.github_workflow import FromGit, Triggers
from csorchestrator.domain.quality import Check
from csorchestrator.toolbox import cscmake, smoke
from csorchestrator.toolbox.cscmake import DEBUG, PARANOID, REL_WITH_DEB_INFO, RELEASE, CsCMake

VERSION = tomllib.loads((Path(__file__).parent / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
"""The version of the release, the final one: the project's (``pyproject.toml``; the same in ``CMakeLists.txt``)."""
CSCMAKE_REF = "v1.4.0-rc3"
"""The first csCMake with csCMake in ``<workspace>/src/csCMake`` (its layout ``standalone`` too)."""
CONFIGURATIONS = (DEBUG, RELEASE, REL_WITH_DEB_INFO, PARANOID)


def create_recipe() -> Recipe:
    p = Project(
        "csSkiTracker", variants=cscmake.default_variants(), git="https://github.com/cscosine", depth=1, version=VERSION
    )
    p.repo("csCMake", ref=CSCMAKE_REF)
    tpl = p.provider("third_party_base_libs", version="0.2.0-rc1")
    foundation = p.provider("csfoundation", version="0.5.0-rc2")
    optimization = p.provider("csoptimization", version="0.3.0-rc2")
    qt = p.provider("csqt6", version="6.12.0-cs.1")

    # no tests: no coverage nor sanitize
    app = p.self_repo().build(CsCMake(*CONFIGURATIONS, checks=(Check.TIDY,)))
    app.depends_on(tpl["eigen3", "CLI11"], foundation["csCore", "csCamera", "csLie", "csVisOpenGL"], qt["qt6"])
    app.depends_on(optimization["csNelson", "csBlockMatrix"])
    app.publish()
    app.deployment("app").smoke(
        "bin/skiTrackerApp",
        "--smoke",
        "{folder}/data/frame_data_bolshunov.std",
        requires=smoke.qt_gui(),
        assessor=smoke.opengl(4, 1),
    )
    return p.recipe(
        profiles=standard_profiles(),
        # Monday 06:10 CET: the last of the build train
        triggers=Triggers(branches=("main",), schedule="10 5 * * 1"),
        csorchestrator=FromGit("next"),
    )
