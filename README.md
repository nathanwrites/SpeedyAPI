# SpeedyAPI

SpeedyAPI is a tiny solo project that explores the idea of quickly sketching out HTTP APIs from a simple configuration file.

The goal is not to be production ready, but to provide a light weekend-style playground for trying out API ideas without thinking about routing boilerplate.

Everything in this repo is written in plain Python with a focus on readability.

## Idea

- Describe endpoints in a `yaml` file.
- Each endpoint can define:
  - path
  - method
  - response status
  - static or templated JSON body
- A tiny runner reads the file and serves the API.

## Quick start (sketch)

- Create a virtualenv.
- Install `pyyaml` and `pytest` if you want to poke around.
- Write a config similar to the examples under `examples/`.
- Run the CLI:

```bash
python -m speedyapi.cli examples/simple.yaml
```
