# OrbitIndex

OrbitIndex is a small command-line tool that helps solo developers keep track of tiny personal projects, ideas, and "orbits" of work.

The goal is to provide a lightweight way to:
- capture project ideas quickly
- add small progress notes as you go
- tag entries so you can filter them later

The tool is intentionally simple: a single executable with a text-based storage backend.


## Basic usage

Add a quick note:

```bash
orbitindex add "Investigate small CLI idea" #cli #experiment
```

List everything tagged as `cli`:

```bash
orbitindex list cli
```



## Development notes

I am keeping this intentionally small so it stays easy to reason about.
If it turns out to be useful, I might split the code into a few more modules
and add a basic config file format. For now I just want a frictionless log.
