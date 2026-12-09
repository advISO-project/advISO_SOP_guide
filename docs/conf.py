# Configuration file for the Sphinx documentation builder.
import os
import sys
from datetime import date

#
# ============================================================================
# GUIDE SETTINGS — edit these to configure your guide
# ============================================================================

guide_name = 'advISO SOP Writing Guide'
author = 'Cardiff University, Public Health Wales, Wellcome Sanger Institute & University of the Western Cape'
copyright = f'{date.today().year}, {author}'
release = '1.0.0'
version = '1.0.0'

under_development = False

guide_subtitle = 'SOP Writing Guide'

# Series sidebar colour, shared by every advISO guide (do not change per guide)
sidebar_color = '#22324A'

# This guide's colour: a bright tone for the dark sidebar, logo and button,
# and a deeper tone for accents on the page.
guide_color = '#65C27C'
guide_color_deep = '#26753E'

github_repo = 'https://github.com/advISO-project/advISO_SOP_guide'

html_logo = '_static/images/logo.png'


# ============================================================================
# Everything below here is Sphinx plumbing — you shouldn't need to change it.
# ============================================================================

project = guide_name

exclude_patterns = [
    '_build',
    '_scripts',
    '_includes',
    'intro.md',
    'toc.md',
]

# -- Extensions --------------------------------------------------------------

extensions = [
    'myst_parser',
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinx.ext.ifconfig',
    'sphinx_design',
    'sphinx_tabs.tabs',
]

# -- MyST (Markdown) configuration ------------------------------------------

myst_enable_extensions = [
    'colon_fence',
    'substitution',
]

today_fmt = "%Y-%m-%d"

myst_substitutions = {
    'guide_name': guide_name,
    'guide_subtitle': guide_subtitle,
    'sidebar_color': sidebar_color,
    'guide_color': guide_color,
    'guide_color_deep': guide_color_deep,

    'release': release,
    'version': version,
    'github_repo': github_repo,
    'github_issues_link': f'[GitHub repository]({github_repo}/issues)',
    'today_date': date.today().strftime(today_fmt),
}

# -- Intersphinx -------------------------------------------------------------

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

# -- HTML output -------------------------------------------------------------

templates_path = ['_templates']
html_theme = 'sphinx_rtd_theme'

html_static_path = ['_static']

# Footer: links, release date and no default "Built with Sphinx" line (the footer template adds its own)
html_show_sphinx = False
html_context = {
    'guide_color': guide_color,
    'guide_color_deep': guide_color_deep,
    'github_repo': github_repo,
    'github_branch': 'main',
    'release_date_long': f"{date.today().day} {date.today():%B %Y}",
}

html_css_files = [
    'custom.css',
    'lightbox.css',
    'exemplar.css',
]

html_js_files = [
    'lightbox.js',
]

html_theme_options = {
    'logo_only': True,
    'display_version': False,
    'collapse_navigation': False,
    'navigation_depth': 3,
}

# -- EPUB output -------------------------------------------------------------

epub_show_urls = 'footnote'

# -- Build-time asset generation ---------------------------------------------

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '_scripts'))
from generate_logo import generate_logo
from generate_buttons import generate_buttons
from generate_contributors import generate_contributors
generate_logo(guide_subtitle, guide_color)
generate_buttons(guide_subtitle, guide_color)
generate_contributors(github_repo)

_css_path = os.path.join(os.path.dirname(__file__), '_static', 'custom.css')
with open(_css_path, 'w') as _f:
    _f.write(f"""/* advISO series sidebar: shared navy, with this guide's colour as the accent */
.wy-nav-side {{ background: #1B2940; }}
.wy-side-nav-search {{ border-bottom: 4px solid {guide_color}; }}
.wy-side-nav-search input[type=text] {{ border-color: transparent; }}
.wy-menu-vertical a {{ color: #C9D4E2; }}
.wy-menu-vertical a:hover {{ background: #2C3E59; color: #fff; }}
.wy-menu-vertical li.current {{ background: #26385A; }}
.wy-menu-vertical li.current > a, .wy-menu-vertical li.toctree-l1.current > a {{ background: #2C3E59; color: #fff; border: none; border-left: 3px solid {guide_color}; font-weight: 700; }}
.wy-menu-vertical li.toctree-l2 a, .wy-menu-vertical li.current li a {{ color: #AEBBCC; background: transparent; border: none; }}
.wy-menu-vertical li.toctree-l2 a:hover {{ background: #2C3E59; color: #fff; }}
.wy-menu-vertical li.current li.current > a {{ color: #fff; font-weight: 700; }}
.wy-menu-vertical button.toctree-expand {{ color: #7F8DA3; }}
.wy-nav-top {{ background: {sidebar_color}; }}

.wy-side-nav-search,
.wy-nav-top {{
    background: {sidebar_color};
}}

.guide-button {{
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0,0,0,.15);
  transition: transform .15s, box-shadow .15s;
}}
.guide-button:hover {{
  transform: translateY(-3px);
  box-shadow: 0 6px 14px rgba(0,0,0,.25);
}}

/* Let tables wrap instead of scrolling sideways: any table given
   :class: wrap-table, and all tables inside example dropdowns */
table.wrap-table td,
table.wrap-table th,
details.sd-dropdown .wy-table-responsive table td,
details.sd-dropdown .wy-table-responsive table th {{
  white-space: normal !important;
}}

/* Coloured accent cards (Introduction and worked example pages) */
.card-accent {{ border-top-width: 5px !important; }}
.accent-green {{ border-top-color: #2E8A5B !important; }}
.accent-blue {{ border-top-color: #1D6492 !important; }}
.accent-purple {{ border-top-color: #7A3E9D !important; }}
.accent-orange {{ border-top-color: #C25A16 !important; }}
.accent-green .sd-octicon {{ fill: #2E8A5B; }}
.accent-blue .sd-octicon {{ fill: #1D6492; }}
.accent-purple .sd-octicon {{ fill: #7A3E9D; }}
.accent-orange .sd-octicon {{ fill: #C25A16; }}
.accent-slate {{ border-top-color: #5B6472 !important; }}
.accent-slate .sd-octicon {{ fill: #5B6472; }}
.accent-green .sd-btn-success {{ background-color: #2E8A5B !important; border-color: #2E8A5B !important; color: #fff !important; }}
.accent-green .sd-btn-success:hover {{ background-color: #1F6743 !important; border-color: #1F6743 !important; }}
.accent-green .sd-btn-success .sd-octicon {{ fill: #fff; }}
.accent-required {{ border-top-color: #0072B2 !important; }}
.accent-pick {{ border-top-color: #E69F00 !important; }}
.accent-optional {{ border-top-color: #A8538A !important; }}
.accent-required .sd-card-text, .accent-pick .sd-card-text, .accent-optional .sd-card-text {{ font-size: 85%; color: #555D6A; }}

/* Building block type banners, coloured to match the building block figures */
.rst-content .admonition.block-required {{ background: #E5F1F8; }}
.rst-content .admonition.block-required .admonition-title {{ background: #0072B2; }}
.rst-content .admonition.block-pick {{ background: #FDF3DE; }}
.rst-content .admonition.block-pick .admonition-title {{ background: #E69F00; color: #14171C; }}
.rst-content .admonition.block-optional {{ background: #F6EBF2; }}
.rst-content .admonition.block-optional .admonition-title {{ background: #A8538A; }}

/* Example SOP extracts: source line and team-coloured rule (team colours match the worked example figures) */
.sx-src {{ font-size: 85%; color: #555D6A; margin: 0 0 12px !important; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
.sx-src code {{ font-size: 95% !important; color: #14171C !important; background: #F1F3F5 !important; border: none !important; padding: 1px 6px !important; border-radius: 4px; }}
.sx-src-icon {{ color: #7A818C; flex: none; }}
.sx-extract {{ border-left: 3px solid #5B6472; padding: 2px 0 2px 16px; margin: 0 0 4px; }}
.sx-extract > :last-child {{ margin-bottom: 0 !important; }}
.sx-pre {{ border-left-color: #7A3E9D; }}
.sx-lab {{ border-left-color: #2E8A5B; }}
.sx-bio {{ border-left-color: #1D6492; }}
.sx-cs {{ border-left-color: #C25A16; }}
.sx-acc {{ border-left-color: #5B6472; }}
/* Building block group labels: look like section headings but stay out of the sidebar */
.rst-content p.rubric.bb-group {{ font-family: "Roboto Slab", "ff-tisa-web-pro", "Georgia", Arial, sans-serif; font-size: 150%; font-weight: 700; text-align: left; margin: 0 0 24px; line-height: 1.2; color: #404040; }}
.rst-content .sx-extract p.rubric.sx-sub {{ font-weight: 700; margin: 18px 0 8px; color: #5B6472; }}
.rst-content .sx-pre p.rubric.sx-sub {{ color: #7A3E9D; }}
.rst-content .sx-lab p.rubric.sx-sub {{ color: #2E8A5B; }}
.rst-content .sx-bio p.rubric.sx-sub {{ color: #1D6492; }}
.rst-content .sx-cs p.rubric.sx-sub {{ color: #C25A16; }}
.rst-content .sx-extract > p:first-child > strong:only-child {{ color: #5B6472; font-size: 112%; }}
.rst-content .sx-pre > p:first-child > strong:only-child {{ color: #7A3E9D; }}
.rst-content .sx-lab > p:first-child > strong:only-child {{ color: #2E8A5B; }}
.rst-content .sx-bio > p:first-child > strong:only-child {{ color: #1D6492; }}
.rst-content .sx-cs > p:first-child > strong:only-child {{ color: #C25A16; }}
.rst-content .sx-src a.sx-src-dl {{ margin-left: auto; font-size: 95%; font-weight: 600; color: #7A3E9D; background: #F4EEF8; border: 1px solid #D9C6E6; border-radius: 999px; padding: 3px 12px; white-space: nowrap; text-decoration: none; }}
.rst-content .sx-src a.sx-src-dl:hover {{ background: #7A3E9D; border-color: #7A3E9D; color: #fff; }}
.sx-src a.sx-src-dl::before {{ content: "\\2193\\00a0"; }}
.rst-content .sx-src a.sx-dl-lab {{ color: #2E8A5B; background: #EAF5EE; border-color: #B9DDC9; }}
.rst-content .sx-src a.sx-dl-lab:hover {{ background: #2E8A5B; border-color: #2E8A5B; color: #fff; }}
.rst-content .sx-src a.sx-dl-bio {{ color: #1D6492; background: #E8F1F8; border-color: #B8D3E6; }}
.rst-content .sx-src a.sx-dl-bio:hover {{ background: #1D6492; border-color: #1D6492; color: #fff; }}
.rst-content .sx-src a.sx-dl-cs {{ color: #C25A16; background: #FBEFE6; border-color: #EECDB5; }}
.rst-content .sx-src a.sx-dl-cs:hover {{ background: #C25A16; border-color: #C25A16; color: #fff; }}
.rst-content .sx-src a.sx-dl-acc {{ color: #5B6472; background: #EEF0F3; border-color: #CDD2D9; }}
.rst-content .sx-src a.sx-dl-acc:hover {{ background: #5B6472; border-color: #5B6472; color: #fff; }}
/* Figures: image and caption in one card, caption in a grey strip with a bold label */
.rst-content figure {{ border: 1px solid #E1E4E8; border-radius: 10px; overflow: hidden; background: #fff; margin: 1.2em auto 1.6em !important; }}
.rst-content figure > a, .rst-content figure > img {{ display: block; padding: 14px 14px 10px; }}
.rst-content figure img {{ display: block; margin: 0 auto !important; }}
.rst-content figure figcaption {{ background: #F3F5F7; border-top: 1px solid #E1E4E8; padding: 9px 14px; margin: 0 !important; text-align: left; font-style: normal; font-size: 14px; line-height: 1.5; color: #555D6A; }}
.rst-content figure figcaption p, .rst-content figure figcaption .caption-text {{ margin: 0 !important; font-size: inherit; line-height: inherit; font-style: normal; }}
.rst-content figure figcaption .caption-text > em:first-child {{ font-style: normal; font-weight: 700; color: #14171C; margin-right: 4px; }}
""")

_settings_path = os.path.join(os.path.dirname(__file__), '_brand_assets', '_settings.html')
with open(_settings_path, 'w') as _f:
    _f.write(f'<p>Current settings: subtitle <strong>"{guide_subtitle}"</strong>, colour <span style="display:inline-block;width:14px;height:14px;background:{guide_color};border-radius:3px;vertical-align:middle;margin-right:4px;border:1px solid #ccc;"></span><strong>{guide_color}</strong>, on the shared navy sidebar.</p>')

# -- Landing page banner: release number and development status ---------------

with open(os.path.join(os.path.dirname(__file__), '_static', 'landing.css'), 'w') as _f:
    _f.write(f':root {{ --g-bright: {guide_color}; --g-deep: {guide_color_deep}; }}\n'
             f'.gh-rel::before {{ content: "Release {release}"; }}\n'
             f'.gh-dev {{ display: {"inline-block" if under_development else "none"}; }}\n')
html_css_files.append('landing.css')
html_css_files.append('pages.css')
html_context['guide_label'] = guide_subtitle

# -- Cache busting: version stamp on our stylesheets ----------------------------
# Browsers keep old copies of CSS files. A short hash of each file's contents is
# added to its link, so an updated stylesheet is always fetched after a change.
import hashlib as _hashlib


def _stamp(name):
    path = os.path.join(os.path.dirname(__file__), '_static', name)
    if '?' in name or not os.path.exists(path):
        return name
    with open(path, 'rb') as _fh:
        return f"{name}?v={_hashlib.md5(_fh.read()).hexdigest()[:8]}"


html_css_files = [_stamp(f) for f in html_css_files]

# -- Custom config values ----------------------------------------------------

def setup(app):
    from page_nav import setup_page_nav
    setup_page_nav(app)
    app.add_config_value('under_development', False, 'env')
