import json
from pathlib import Path

from soco.plugins.sharelink import ShareLinkPlugin

from jukebox.domain.entities import Disc, DiscMetadata, Library

LIBRARY_EXAMPLE_PATH = Path(__file__).parents[4] / "library.example.json"


def test_library():
    discs = {"tag:123": Disc(uri="uri:123", metadata=DiscMetadata())}
    library = Library(discs=discs)
    assert library.discs == discs


def test_library_example_is_valid():
    """library.example.json should load without validation errors"""
    data = json.loads(LIBRARY_EXAMPLE_PATH.read_text(encoding="utf-8"))
    library = Library.model_validate(data)
    assert len(library.discs) == 8


def test_library_example_links_are_supported():
    """Every streaming service entry in library.example.json should be recognized as a share link"""
    data = json.loads(LIBRARY_EXAMPLE_PATH.read_text(encoding="utf-8"))
    sharelink = ShareLinkPlugin(None)
    uris = [
        disc["uri"]
        for tag, disc in data["discs"].items()
        if tag.startswith(("spotify:", "tidal:", "deezer:", "apple:"))
    ]
    assert len(uris) == 5
    assert [uri for uri in uris if not sharelink.is_share_link(uri)] == []
