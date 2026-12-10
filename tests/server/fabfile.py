# Fabfile used by run.sh to deploy the demo project into the test container.
# It follows fagungis/example_fabfile.py, only the values differ.
import os
from os.path import join
from fabric.api import env, task
from fagungis.tasks import *


@task
def testserver():
    env.project = 'demo'
    env.repository = '/srv/git/demo.git'
    env.branch = 'master'
    env.vcs = 'git'
    env.hosts = ['deploy@127.0.0.1:%s' % os.environ.get('SSH_PORT', '2222')]
    env.key_filename = os.environ['SSH_KEY']
    env.disable_known_hosts = True
    env.additional_packages = ['git']
    env.django_user = 'django'
    env.django_user_group = env.django_user
    env.django_user_home = join('/opt', env.django_user)
    env.projects_path = join(env.django_user_home, 'projects')
    env.code_root = join(env.projects_path, env.project)
    env.django_project_root = env.code_root
    env.django_project_settings = 'settings'
    env.django_local_settings_file = None
    env.django_media_path = join(env.code_root, 'media')
    env.django_static_path = join(env.code_root, 'static')
    env.django_media_url = '/site_media/media/'
    env.django_media_root = env.code_root
    env.django_static_url = '/site_media/static/'
    env.django_static_root = env.code_root
    env.south_used = False
    env.virtenv = join(env.django_user_home, 'envs', env.project)
    env.virtenv_options = ['distribute', 'no-site-packages', ]
    env.requirements_file = join(env.code_root, 'requirements.txt')
    env.ask_confirmation = False

    env.gunicorn_bind = "127.0.0.1:8100"
    env.gunicorn_logfile = '%(django_user_home)s/logs/projects/%(project)s_gunicorn.log' % env
    env.rungunicorn_script = '%(django_user_home)s/scripts/rungunicorn_%(project)s.sh' % env
    env.gunicorn_workers = 2
    env.gunicorn_worker_class = "sync"
    env.gunicorn_loglevel = "info"

    env.nginx_server_name = 'demo.test'
    env.nginx_conf_file = '%(django_user_home)s/configs/nginx/%(project)s.conf' % env
    env.nginx_client_max_body_size = 10
    env.nginx_htdocs = '%(django_user_home)s/htdocs' % env
    env.nginx_https = False

    env.supervisor_program_name = env.project
    env.supervisorctl = '/usr/bin/supervisorctl'
    env.supervisor_autostart = 'true'
    env.supervisor_autorestart = 'true'
    env.supervisor_redirect_stderr = 'true'
    env.supervisor_stdout_logfile = '%(django_user_home)s/logs/projects/supervisord_%(project)s.log' % env
    env.supervisord_conf_file = '%(django_user_home)s/configs/supervisord/%(project)s.conf' % env
