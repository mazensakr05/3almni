# Stages

Input for all stages: `data/incident01.log` (read from stdin or from the file).

## Stage 1: Observe

Count the server errors (status 500 to 599) for each path.

Print one line `PATH COUNT` per path that has at least one server error. Sort by count (highest first). If counts tie, sort by path alphabetically. If there are no server errors, print `NONE`.

## Stage 2: Analyze

Look only at the path with the most server errors.

Print exactly two lines:

```
servers=<comma-separated servers that have at least one error, alphabetical>
first_error=<time of the first error, HH:MM:SS>
```

## Stage 3: Report and react

Print exactly five lines:

```
path=<the failing path>
servers=<same as stage 2>
first_error=<same as stage 2>
errors=<number of server errors on that path>
action=<rollback | restart | none>
```

Choose `action` from what the data and the story tell you.

## Format example (not the real answer)

```
path=/example
servers=web-1
first_error=12:00:00
errors=3
action=restart
```
