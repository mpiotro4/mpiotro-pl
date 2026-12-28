import datetime
import re

import markdown


_MARKDOWN_EXTENSIONS = [
    'tables',
    'fenced_code',
    'codehilite',
    'nl2br',
    'pymdownx.arithmatex',
]

_MARKDOWN_EXTENSION_CONFIGS = {
    'codehilite': {
        'guess_lang': False,
        'use_pygments': False,
        'noclasses': True,
    },
    'pymdownx.arithmatex': {
        'generic': True,
        'preview': False,
    },
}


# Prism languages that are not part of prism.min.js, mapped from fence names.
_PRISM_COMPONENTS = {
    'java': 'java', 'sql': 'sql', 'yaml': 'yaml', 'yml': 'yaml', 'python': 'python',
    'bash': 'bash', 'sh': 'bash', 'json': 'json', 'scss': 'scss',
    'docker': 'docker', 'dockerfile': 'docker', 'markdown': 'markdown', 'md': 'markdown',
}


def prism_components(html: str) -> list:
    """Prism component files needed by the code blocks in rendered HTML."""
    used = re.findall(r'class="language-([\w+-]+)"', html)
    return sorted({_PRISM_COMPONENTS[name] for name in used if name in _PRISM_COMPONENTS})


def parse_multilingual_content(content: str) -> tuple[str, str]:
    """Split markdown content into Polish and English sections.

    Expects the content to use '## PL' and '## EN' headings as delimiters.
    If neither marker is present, the full content is returned for both languages.
    """
    if '## PL' in content and '## EN' in content:
        pl_start = content.find('## PL') + len('## PL')
        pl_end = content.find('## EN')
        content_pl = content[pl_start:pl_end].strip()

        en_start = content.find('## EN') + len('## EN')
        content_en = content[en_start:].strip()
    else:
        content_pl = content
        content_en = content

    return content_pl, content_en


def date_sort_key(item: dict):
    """Sort key for a parsed post/project dict: its 'date' field when that's
    an actual date (frontmatter's unquoted YAML dates parse to
    datetime.date/datetime automatically), otherwise datetime.date.min so a
    missing or malformed date sorts as oldest instead of crashing the sort
    (comparing a date against a plain string raises TypeError)."""
    date = item.get('date')
    return date if isinstance(date, datetime.date) else datetime.date.min


def render_markdown(text: str) -> str:
    """Convert markdown text to HTML with the project's standard extensions."""
    html = markdown.markdown(
        text,
        extensions=_MARKDOWN_EXTENSIONS,
        extension_configs=_MARKDOWN_EXTENSION_CONFIGS,
    )
    return html.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')
