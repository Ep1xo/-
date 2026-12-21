FROM alpine:3.24

LABEL org.opencontainers.image.authors="Новіков Іван"
LABEL group="6.1214-пі-2"
LABEL org.opencontainers.image.version="1.0"

RUN apk add --no-cache caddy

COPY index.html /var/www/html/index.html

EXPOSE 80

CMD ["caddy", "file-server", "--root", "/var/www/html", "--listen", ":80"]