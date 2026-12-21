"""The recipe: what it releases, and its version, the same everywhere it is written."""

import re
from pathlib import Path

from csSkiTracker_project import VERSION, create_recipe

ROOT = Path(__file__).parents[2]


def test_the_release_has_the_application_and_its_deployment() -> None:
    recipe = create_recipe()
    assert [p.repo for p in recipe.published] == ["csSkiTracker"]
    ids = {step.id for step in recipe.steps}
    assert {"deployment/app", "smoke/app"} <= ids  # released, and run from its archive


def test_the_version_is_the_one_of_cmake() -> None:
    cmake = (ROOT / "CMakeLists.txt").read_text(encoding="utf-8")
    found = re.search(r"project\(csSkiTrackerSol VERSION (\S+)", cmake)
    assert found is not None and found[1] == VERSION
