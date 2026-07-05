# Code Generator Assignment

## Goal
Build a schema-driven code generator with Jinja2, generate binary serialization helpers, and use them in TCP/IP client-server programs.

## Files
- interface.json: schema definition
- generator.py: reads schema and generates Python code
- templates/message.py.j2: Jinja2 template
- generated/message.py: generated module
- client.py: TCP/IP client
- server.py: TCP/IP server

## Run
1. python generator.py
2. python server.py
3. python client.py

## Repository workflow
- Run python scripts/auto_commit.py --message "<commit message>"
- Watcher runs in background and commits changes automatically
