sudo kill -9 $(sudo lsof -t -i:8050)
sudo kill -9 $(sudo lsof -t -i:2844)
uwsgi --socket 10.10.5.59:8050 --protocol=http -w wsgi
