from markupsafe import Markup

from splent_framework.app_factory import create_splent_app
from splent_framework.hooks.template_hooks import register_template_hook
from splent_framework.nav.nav_registry import register_nav_item

_SOURCE = Markup(
    '<a class="splent-source" href="https://git.splent.io/splent-io" '
    'target="_blank" rel="noreferrer">'
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="6" r="2.5"/>'
    '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="8" r="2.5"/>'
    '<path d="M6 8.5v7"/><path d="M18 10.5c0 4-6 3.5-10.5 6"/></svg>Source</a>'
)


def _source_link():
    return _SOURCE


def create_app(config_name=None):
    # No profile named: the framework follows SPLENT_ENV (dev, prod, test).
    app = create_splent_app(__name__, config_name)
    # The bar splent.io and docs.splent.io share, in the same order: these two
    # go before the entries the features register (10 to 30), Source goes last.
    register_nav_item(
        "splent_site", "Overview", "https://splent.io/", order=1, icon="globe"
    )
    register_nav_item(
        "splent_docs", "Docs", "https://docs.splent.io/", order=2, icon="book-open"
    )
    register_template_hook("layout.nav.end", _source_link, order=900)
    return app
