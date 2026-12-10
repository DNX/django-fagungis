from django.db import connection
from django.http import HttpResponse
from django.urls import path


def hits(request):
    # gunicorn runs as the django user, this checks that it can write the sqlite db
    with connection.cursor() as cursor:
        cursor.execute('CREATE TABLE IF NOT EXISTS hits (id INTEGER PRIMARY KEY)')
        cursor.execute('INSERT INTO hits DEFAULT VALUES')
        cursor.execute('SELECT COUNT(*) FROM hits')
        count = cursor.fetchone()[0]
    return HttpResponse('hits %d\n' % count)


urlpatterns = [
    path('', lambda request: HttpResponse('Hello from fagungis\n')),
    path('hits', hits),
]
