#!/bin/sh
scp -i ops/id_ed25519 build.tar.gz deploy@host.example.invalid:/srv/app/
