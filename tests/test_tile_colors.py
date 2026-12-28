"""How the device draws its colour codes, declared in its device models.

A white housing draws white (69) as black and black (70) as white. The
model says so in ``appearance.tileColors`` (FiestaUI's DeviceModel), so
FiestaBoard and FiestaUI draw previews from this declaration instead of a
white-board rule of their own.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.plugins.manifest import load_manifest

PLUGIN_DIR = Path(__file__).resolve().parents[1]
MODELS = {m["id"]: m for m in json.loads((PLUGIN_DIR / "output" / "device-models.json").read_text())}
WHITE_BOARD_SWAP = {"board_color": {"white": {"69": "#1a1a1a", "70": "#ffffff"}}}


@pytest.mark.parametrize("model_id", ["vestaboard_flagship", "vestaboard_note", "vestaboard_note_array"])
def test_vestaboard_declares_the_white_board_swap(model_id):
    """every Vestaboard model: a white board shows white tiles as black and black as white."""
    appearance = MODELS[model_id]["appearance"]
    assert appearance["tileColors"] == WHITE_BOARD_SWAP
    # Only for a setting the model offers, so a board can choose it.
    assert "white" in appearance["options"]["board_color"]


def test_the_manifest_loads_with_the_declaration():
    """FiestaBoard validates the device models (the ``$ref``) when it loads the manifest."""
    manifest, errors = load_manifest(PLUGIN_DIR / "manifest.json")
    assert errors == []
    assert manifest is not None
