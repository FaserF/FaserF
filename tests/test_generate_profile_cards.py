"""Unit tests for dual-theme GitHub profile SVG generation."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_profile_cards import (  # noqa: E402
    aggregate_languages,
    default_snapshot_metrics,
    write_cards,
)
from svg_templates import (  # noqa: E402
    LanguageSlice,
    ProfileMetrics,
    render_hero_svg,
    render_stats_svg,
)


def test_generated_svgs_are_valid_xml_and_deterministic(tmp_path: Path) -> None:
    metrics = default_snapshot_metrics()
    paths = write_cards(metrics, tmp_path)
    assert len(paths) == 4

    for path in paths:
        content = path.read_text(encoding="utf-8")
        root = ET.fromstring(content)
        assert root.tag.endswith("svg")
        assert "tailnet" not in content.lower()
        assert "100.64." not in content

    assert render_hero_svg(metrics, "dark") == render_hero_svg(metrics, "dark")
    assert render_hero_svg(metrics, "light") == render_hero_svg(metrics, "light")
    assert render_stats_svg(metrics, "dark") == render_stats_svg(metrics, "dark")
    assert render_stats_svg(metrics, "light") == render_stats_svg(metrics, "light")


def test_xml_escaping_prevents_injection() -> None:
    metrics = ProfileMetrics(
        login="FaserF",
        display_name="Fabian <Test> & Co",
        location="Munich & Bavaria",
        public_repos=10,
        active_original_repos=8,
        total_stars=42,
        total_forks=5,
        commits_12m=100,
        prs_12m=12,
        ha_integrations=3,
        ha_addons=2,
        languages=(LanguageSlice("C#", "#178600", 100.0),),
    )
    hero = render_hero_svg(metrics, "dark")
    stats = render_stats_svg(metrics, "light")
    assert ET.fromstring(hero).tag.endswith("svg")
    assert ET.fromstring(stats).tag.endswith("svg")
    assert "Fabian &lt;Test&gt; &amp; Co" in hero


def test_aggregate_languages_filters_forks_archives_and_markup() -> None:
    repos = [
        {
            "isFork": False,
            "isArchived": False,
            "languages": {
                "edges": [
                    {"size": 600, "node": {"name": "Python", "color": "#3572A5"}},
                    {"size": 400, "node": {"name": "Go", "color": "#00ADD8"}},
                    {"size": 9999, "node": {"name": "HTML", "color": "#e34c26"}},
                ]
            },
        },
        {
            "isFork": True,
            "isArchived": False,
            "languages": {
                "edges": [{"size": 99999, "node": {"name": "Java", "color": "#b07219"}}]
            },
        },
        {
            "isFork": False,
            "isArchived": True,
            "languages": {
                "edges": [{"size": 99999, "node": {"name": "Ruby", "color": "#701516"}}]
            },
        },
    ]
    slices = aggregate_languages(repos)
    names = [s.name for s in slices]
    assert names == ["Python", "Go"]
    assert round(sum(s.percent for s in slices), 1) == 100.0
