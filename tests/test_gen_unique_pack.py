from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "gen_unique_pack.py"


@pytest.fixture(scope="module")
def gen():
    spec = importlib.util.spec_from_file_location("gen_unique_pack", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("frames", [1, 2, 8, 16])
def test_unique_frames_has_no_duplicate_frames(gen, frames: int) -> None:
    seq = gen.unique_frames("rice", "2026-12-30a", frames=frames)

    assert len(seq) == frames
    assert len({tuple(map(tuple, frame)) for frame in seq}) == frames
    assert all(len(frame) == gen.JOINTS for frame in seq)
    assert all(len(point) == 3 for frame in seq for point in frame)


def test_unique_frames_is_deterministic_and_gloss_specific(gen) -> None:
    first = gen.unique_frames("rice", "2026-12-30a")
    assert first == gen.unique_frames("rice", "2026-12-30a")
    assert first != gen.unique_frames("water", "2026-12-30a")
    assert first != gen.unique_frames("rice", "2026-12-30b")


def test_phase_for_matches_documented_seed_formula(gen) -> None:
    seed = hashlib.sha256(b"demo-asl:rice:2026-12-30a").hexdigest()[0:8]
    phase = gen.phase_for("rice", "2026-12-30a")

    assert phase == int(seed, 16) / 0xFFFFFFFF
    assert phase == gen.phase_for("rice", "2026-12-30a")
    assert 0.0 <= phase <= 1.0


def test_build_metadata(gen) -> None:
    payload = gen.build("rice", "2026-12-30a")

    assert payload["gloss"] == "rice"
    assert payload["language"] == "demo-asl"
    assert payload["fps"] == 15
    assert payload["source"] == "synthetic-unique-30a"
    assert payload["extractor"] == "unique-synthetic"
    assert payload["frames"] == gen.unique_frames("rice", "2026-12-30a")
