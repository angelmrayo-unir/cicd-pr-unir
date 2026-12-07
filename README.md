# UNIR DevOps CI/CD Repository

This repository demonstrates basic Git workflows for the CI/CD subject at UNIR.

## Requirements

- Go 1.x

## Run the program

The program accepts a text file containing one word per line and whether duplicate words should be removed:

```bash
go run main.go <filename> <dup>
```

Arguments:

- `filename`: name of a text file containing one word per line.
- `dup`: `yes` to remove duplicate words or `no` to keep duplicates.

Example:

```bash
go run main.go words.txt yes
```

If the file does not exist, the program uses its default Hogwarts house names.

## Run the unit tests

```bash
go test .
```