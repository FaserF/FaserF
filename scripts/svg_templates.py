"""Deterministic dual-theme (dark/light) SVG builders for FaserF GitHub profile cards."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
)
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


@dataclass(frozen=True)
class LanguageSlice:
    """Single language share for the stacked distribution bar."""

    name: str
    color: str
    percent: float


@dataclass(frozen=True)
class ProfileMetrics:
    """Snapshot of GitHub and ecosystem metrics rendered into profile SVGs."""

    login: str
    display_name: str
    location: str
    public_repos: int
    active_original_repos: int
    total_stars: int
    total_forks: int
    commits_12m: int
    prs_12m: int
    ha_integrations: int
    ha_addons: int
    languages: tuple[LanguageSlice, ...]

    @property
    def ha_total(self) -> int:
        return self.ha_integrations + self.ha_addons


@dataclass(frozen=True)
class Palette:
    """Color tokens for a single GitHub color scheme."""

    bg: str
    surface: str
    tile_bg: str
    border: str
    dot: str
    text_primary: str
    text_secondary: str
    text_muted: str
    accent_cyan: str
    accent_violet: str
    accent_emerald: str
    pill_bg: str
    pill_border: str
    glow_opacity: str


DARK_PALETTE = Palette(
    bg="#0D1117",
    surface="#161B22",
    tile_bg="#0D1117",
    border="#30363D",
    dot="#262C36",
    text_primary="#F0F6FC",
    text_secondary="#9DA7B3",
    text_muted="#7D8590",
    accent_cyan="#38BDF8",
    accent_violet="#A78BFA",
    accent_emerald="#34D399",
    pill_bg="#1C2330",
    pill_border="#30363D",
    glow_opacity="0.14",
)

LIGHT_PALETTE = Palette(
    bg="#FFFFFF",
    surface="#F6F8FA",
    tile_bg="#FFFFFF",
    border="#D0D7DE",
    dot="#DCE3EA",
    text_primary="#1F2328",
    text_secondary="#57606A",
    text_muted="#6E7781",
    accent_cyan="#0284C7",
    accent_violet="#7C3AED",
    accent_emerald="#059669",
    pill_bg="#FFFFFF",
    pill_border="#D0D7DE",
    glow_opacity="0.09",
)


def _fmt_compact(value: int) -> str:
    """Format integer with thousands separators."""
    return f"{value:,}"


def _round_down_milestone(value: int, step: int) -> str:
    """Format milestone like 670+ or 12,400+."""
    if value < step:
        return str(value)
    return f"{(value // step) * step:,}+"


def render_hero_svg(metrics: ProfileMetrics, theme: str) -> str:
    """Render the 880x216 dual-theme profile hero banner SVG."""
    p = DARK_PALETTE if theme == "dark" else LIGHT_PALETTE
    name = escape(metrics.display_name)
    login = escape(metrics.login)
    location = escape(metrics.location.upper())
    stars_label = escape(
        f"· {_round_down_milestone(metrics.total_stars, 10)} ★ · {metrics.public_repos} repos"
    )
    ha_label = escape(f"· {metrics.ha_total}+ HA projects")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="216" viewBox="0 0 880 216" role="img" aria-label="{name} (@{login}) GitHub Profile Header">
  <defs>
    <linearGradient id="accent-bar-{theme}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p.accent_cyan}"/>
      <stop offset="52%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="{p.accent_violet}"/>
    </linearGradient>
    <radialGradient id="glow-left-{theme}" cx="15%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{p.accent_cyan}" stop-opacity="{p.glow_opacity}"/>
      <stop offset="100%" stop-color="{p.accent_cyan}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-right-{theme}" cx="88%" cy="85%" r="48%">
      <stop offset="0%" stop-color="{p.accent_violet}" stop-opacity="{p.glow_opacity}"/>
      <stop offset="100%" stop-color="{p.accent_violet}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dot-grid-{theme}" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="{p.dot}"/>
    </pattern>
    <clipPath id="hero-clip-{theme}">
      <rect x="1" y="1" width="878" height="214" rx="15"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hero-clip-{theme})">
    <rect x="0" y="0" width="880" height="216" fill="{p.surface}"/>
    <rect x="500" y="0" width="380" height="216" fill="url(#dot-grid-{theme})" opacity="0.75"/>
    <rect x="0" y="0" width="880" height="216" fill="url(#glow-left-{theme})"/>
    <rect x="0" y="0" width="880" height="216" fill="url(#glow-right-{theme})"/>
    <rect x="0" y="0" width="880" height="4" fill="url(#accent-bar-{theme})"/>
  </g>
  <rect x="1" y="1" width="878" height="214" rx="15" fill="none" stroke="{p.border}" stroke-width="1.2"/>

  <!-- Top Eyebrow Row -->
  <rect x="32" y="26" width="292" height="26" rx="13" fill="{p.pill_bg}" stroke="{p.pill_border}" stroke-width="1"/>
  <circle cx="48" cy="39" r="4" fill="{p.accent_emerald}"/>
  <text x="60" y="43" fill="{p.text_secondary}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="0.5">{location} · AUTOMATION &amp; AI</text>

  <text x="848" y="43" text-anchor="end" fill="{p.text_muted}" font-family="{FONT_MONO}" font-size="12" font-weight="600">@{login} · github.com/{login}</text>

  <!-- Primary Identity -->
  <text x="32" y="100" fill="{p.text_primary}" font-family="{FONT_SANS}" font-size="34" font-weight="800" letter-spacing="-0.8">{name}</text>
  <text x="242" y="100" fill="{p.text_muted}" font-family="{FONT_SANS}" font-size="21" font-weight="500">/ Systems &amp; Automation Architect</text>

  <!-- Focus Tagline -->
  <text x="32" y="132" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="14.5" font-weight="500">Smart Home Ecosystems (Home Assistant) · Vibecoding &amp; Autonomous AI Agents · Self-Hosted DevOps</text>

  <!-- 3 Focus Chips -->
  <g>
    <rect x="32" y="156" width="262" height="36" rx="10" fill="{p.pill_bg}" stroke="{p.pill_border}" stroke-width="1"/>
    <circle cx="50" cy="174" r="4.5" fill="{p.accent_cyan}"/>
    <text x="64" y="179" fill="{p.text_primary}" font-family="{FONT_SANS}" font-size="13" font-weight="700">Smart Home</text>
    <text x="150" y="179" fill="{p.text_secondary}" font-family="{FONT_MONO}" font-size="11">{ha_label}</text>
  </g>
  <g>
    <rect x="308" y="156" width="264" height="36" rx="10" fill="{p.pill_bg}" stroke="{p.pill_border}" stroke-width="1"/>
    <circle cx="326" cy="174" r="4.5" fill="{p.accent_violet}"/>
    <text x="340" y="179" fill="{p.text_primary}" font-family="{FONT_SANS}" font-size="13" font-weight="700">Vibecoding</text>
    <text x="418" y="179" fill="{p.text_secondary}" font-family="{FONT_MONO}" font-size="11">· Agents · MCP · CI</text>
  </g>
  <g>
    <rect x="586" y="156" width="262" height="36" rx="10" fill="{p.pill_bg}" stroke="{p.pill_border}" stroke-width="1"/>
    <circle cx="604" cy="174" r="4.5" fill="{p.accent_emerald}"/>
    <text x="618" y="179" fill="{p.text_primary}" font-family="{FONT_SANS}" font-size="13" font-weight="700">Open Source</text>
    <text x="706" y="179" fill="{p.text_secondary}" font-family="{FONT_MONO}" font-size="10.4">{stars_label}</text>
  </g>
</svg>
"""


def _render_language_bar(
    languages: tuple[LanguageSlice, ...],
    theme: str,
    x: int,
    y: int,
    width: int,
    height: int,
) -> tuple[str, str]:
    """Build SVG rects for stacked language bar and its 2-row legend."""
    bar_parts: list[str] = []
    cursor = float(x)
    total = sum(lang.percent for lang in languages) or 100.0
    for idx, lang in enumerate(languages):
        seg_w = (
            (x + width) - cursor
            if idx == len(languages) - 1
            else (lang.percent / total) * width
        )
        seg_w = max(seg_w, 0.0)
        bar_parts.append(
            f'    <rect x="{cursor:.2f}" y="{y}" width="{seg_w:.2f}" height="{height}" fill="{escape(lang.color)}"/>'
        )
        cursor += seg_w

    legend_parts: list[str] = []
    col_widths = (0, 128, 250)
    for idx, lang in enumerate(languages[:6]):
        row = idx // 3
        col = idx % 3
        lx = x + col_widths[col]
        ly = y + 32 + row * 24
        label = escape(f"{lang.name} {lang.percent:.1f}%")
        legend_parts.append(
            f'  <circle cx="{lx + 4}" cy="{ly - 4}" r="3.8" fill="{escape(lang.color)}"/>\n'
            f'  <text x="{lx + 13}" y="{ly}" fill="{{LEGEND_COLOR}}" font-family="{FONT_MONO}" font-size="10.8">{label}</text>'
        )

    bar_svg = (
        f'  <clipPath id="lang-bar-clip-{theme}">\n'
        f'    <rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{height // 2}"/>\n'
        f"  </clipPath>\n"
        f'  <g clip-path="url(#lang-bar-clip-{theme})">\n'
        + "\n".join(bar_parts)
        + "\n  </g>"
    )
    return bar_svg, "\n".join(legend_parts)


def render_stats_svg(metrics: ProfileMetrics, theme: str) -> str:
    """Render the 880x220 dual-theme telemetry & language distribution SVG."""
    p = DARK_PALETTE if theme == "dark" else LIGHT_PALETTE
    bar_svg, legend_raw = _render_language_bar(
        metrics.languages, theme=theme, x=474, y=132, width=380, height=11
    )
    legend_svg = legend_raw.replace("{LEGEND_COLOR}", p.text_secondary)

    stars_val = escape(_fmt_compact(metrics.total_stars))
    commits_val = escape(f"{_fmt_compact(metrics.commits_12m)}")
    repos_val = escape(_fmt_compact(metrics.public_repos))
    prs_val = escape(_fmt_compact(metrics.prs_12m))
    ha_int_val = escape(f"{metrics.ha_integrations}+")
    ha_add_val = escape(f"{metrics.ha_addons}+")
    forks_val = escape(_fmt_compact(metrics.total_forks))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="220" viewBox="0 0 880 220" role="img" aria-label="GitHub Impact and Ecosystem Telemetry for @{escape(metrics.login)}">
  <defs>
    <linearGradient id="stats-rule-{theme}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p.accent_cyan}"/>
      <stop offset="100%" stop-color="{p.accent_violet}"/>
    </linearGradient>
  </defs>

  <!-- Left Panel: GitHub Impact -->
  <rect x="1" y="1" width="430" height="218" rx="15" fill="{p.surface}" stroke="{p.border}" stroke-width="1.2"/>
  <text x="24" y="30" fill="{p.text_muted}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.2">GITHUB IMPACT · LIVE</text>
  <rect x="24" y="39" width="382" height="1.5" fill="url(#stats-rule-{theme})" opacity="0.45"/>

  <!-- 2x2 KPI Tiles -->
  <g>
    <rect x="24" y="54" width="184" height="68" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="40" y="88" fill="{p.accent_cyan}" font-family="{FONT_SANS}" font-size="25" font-weight="800">{stars_val}</text>
    <text x="40" y="109" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="12" font-weight="500">Total GitHub Stars</text>
  </g>
  <g>
    <rect x="222" y="54" width="184" height="68" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="238" y="88" fill="{p.accent_violet}" font-family="{FONT_SANS}" font-size="25" font-weight="800">{commits_val}</text>
    <text x="238" y="109" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="12" font-weight="500">12-Month Commits</text>
  </g>
  <g>
    <rect x="24" y="134" width="184" height="68" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="40" y="168" fill="{p.text_primary}" font-family="{FONT_SANS}" font-size="25" font-weight="800">{repos_val}</text>
    <text x="40" y="189" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="12" font-weight="500">Public Repositories</text>
  </g>
  <g>
    <rect x="222" y="134" width="184" height="68" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="238" y="168" fill="{p.accent_emerald}" font-family="{FONT_SANS}" font-size="25" font-weight="800">{prs_val}</text>
    <text x="238" y="189" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="12" font-weight="500">12-Month Pull Requests</text>
  </g>

  <!-- Right Panel: Ecosystem & Languages -->
  <rect x="449" y="1" width="430" height="218" rx="15" fill="{p.surface}" stroke="{p.border}" stroke-width="1.2"/>
  <text x="474" y="30" fill="{p.text_muted}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.2">ECOSYSTEM &amp; LANGUAGES</text>
  <rect x="474" y="39" width="380" height="1.5" fill="url(#stats-rule-{theme})" opacity="0.45"/>

  <!-- 3 Ecosystem Mini-Tiles -->
  <g>
    <rect x="474" y="54" width="118" height="54" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="488" y="80" fill="{p.accent_cyan}" font-family="{FONT_SANS}" font-size="20" font-weight="800">{ha_int_val}</text>
    <text x="488" y="98" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="11">HA Integrations</text>
  </g>
  <g>
    <rect x="605" y="54" width="118" height="54" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="619" y="80" fill="{p.accent_violet}" font-family="{FONT_SANS}" font-size="20" font-weight="800">{ha_add_val}</text>
    <text x="619" y="98" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="11">HA Add-ons</text>
  </g>
  <g>
    <rect x="736" y="54" width="118" height="54" rx="10" fill="{p.tile_bg}" stroke="{p.border}" stroke-width="1"/>
    <text x="750" y="80" fill="{p.text_primary}" font-family="{FONT_SANS}" font-size="20" font-weight="800">{forks_val}</text>
    <text x="750" y="98" fill="{p.text_secondary}" font-family="{FONT_SANS}" font-size="11">Total Forks</text>
  </g>

  <!-- Language Distribution -->
  <text x="474" y="124" fill="{p.text_muted}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6">ACTIVE ORIGINAL REPO CODEBASE SHARE</text>
{bar_svg}
{legend_svg}
</svg>
"""
