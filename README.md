# SpeedyAPI

SpeedyAPI is a small solo project that explores the idea of quickly sketching out HTTP APIs from a simple configuration file.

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

## Status

This is an experiment and is not intended for real-world deployments.

