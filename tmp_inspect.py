import importlib

for name in ('MySQLdb','_mysql','mysqlclient'):
    try:
        mod = importlib.import_module(name)
        print(name, '->', getattr(mod, '__file__', None), getattr(mod, '__version__', None))
    except Exception as e:
        print(name, 'import error:', e)

try:
    import pymysql
    print('pymysql ->', getattr(pymysql, '__file__', None), getattr(pymysql, '__version__', None))
except Exception as e:
    print('pymysql import error:', e)
