from datetime import date

from flask import Blueprint, Response, current_app, render_template, url_for

from app.services.blog_service import get_all_posts
from app.services.project_service import get_all_projects
from app.translations import translations

main_bp = Blueprint('main', __name__)


@main_bp.route('/', defaults={'lang': 'en'})
@main_bp.route('/pl/', defaults={'lang': 'pl'})
def index(lang):
    return render_template('index.html', lang=lang, translations=translations[lang])


@main_bp.route('/sitemap.xml')
def sitemap():
    pages = []
    for lang in translations:
        for endpoint in ('main.index', 'blog.index', 'projects.index'):
            pages.append((url_for(endpoint, lang=lang), None))
        for endpoint, items in (('blog.post', get_all_posts()), ('projects.project', get_all_projects())):
            for item in items:
                modified = item.get('updated') or item.get('date')
                pages.append((url_for(endpoint, lang=lang, slug=item['slug']),
                              modified if isinstance(modified, date) else None))
    return Response(render_template('sitemap.xml', pages=pages), mimetype='application/xml')


@main_bp.route('/robots.txt')
def robots():
    sitemap_url = current_app.config['SITE_URL'] + url_for('main.sitemap')
    return Response(f'User-agent: *\nAllow: /\n\nSitemap: {sitemap_url}\n', mimetype='text/plain')
