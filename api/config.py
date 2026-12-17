import os
from urllib.parse import quote


def database_url():
    url = os.environ['DATABASE_URL']
    if '[YOUR-DATABASE-PASSWORD]' in url:
        password = os.environ.get('DB_PASSWORD')
        if not password:
            raise RuntimeError('Falta DB_PASSWORD en las variables de entorno')
        return url.replace('[YOUR-DATABASE-PASSWORD]', quote(password, safe=''))
    return url
