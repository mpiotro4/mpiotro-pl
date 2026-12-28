from datetime import date, datetime

DEFAULT_LANGUAGE = 'en'


def format_date(date_obj, lang='en'):
    """Format date according to language"""
    if not date_obj:
        return ''

    # Ensure we have a date object (datetime is a subclass of date)
    if isinstance(date_obj, str):
        try:
            date_obj = datetime.strptime(date_obj, '%Y-%m-%d')
        except (ValueError, TypeError):
            return date_obj

    if not isinstance(date_obj, date):
        return str(date_obj)

    # Polish month names
    polish_months = {
        1: 'stycznia', 2: 'lutego', 3: 'marca', 4: 'kwietnia',
        5: 'maja', 6: 'czerwca', 7: 'lipca', 8: 'sierpnia',
        9: 'września', 10: 'października', 11: 'listopada', 12: 'grudnia'
    }

    if lang == 'pl':
        return f"{date_obj.day} {polish_months[date_obj.month]} {date_obj.year}"
    else:
        return f"{date_obj:%B} {date_obj.day}, {date_obj.year}"


translations = {
    'pl': {
        'title': 'Marcin Piotrowski - Software Engineer',
        'description': 'Marcin Piotrowski, Software Engineer (Java). Doświadczenie, projekty i blog o programowaniu oraz AI.',
        'about_me': 'O mnie',
        'projects': 'Projekty',
        'blog': 'Blog',
        'read_more': 'Czytaj więcej',
        'back_to_blog': 'Powrót do bloga',
        'no_posts': 'Brak postów na blogu.',
        'back_to_projects': 'Powrót do projektów',
        'no_projects': 'Brak projektów.',
        'published': 'Opublikowano',
        'updated': 'Zaktualizowano',
        'author': 'Autor',
        'tags': 'Tagi',
    },
    'en': {
        'title': 'Marcin Piotrowski - Software Engineer',
        'description': 'Marcin Piotrowski, Software Engineer (Java). Experience, projects and a blog about programming and AI.',
        'about_me': 'About Me',
        'projects': 'Projects',
        'blog': 'Blog',
        'read_more': 'Read more',
        'back_to_blog': 'Back to blog',
        'no_posts': 'No posts yet.',
        'back_to_projects': 'Back to projects',
        'no_projects': 'No projects yet.',
        'published': 'Published',
        'updated': 'Updated',
        'author': 'Author',
        'tags': 'Tags',
    }
}
