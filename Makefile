.PHONY: run test lint

IMAGE := python:3.13-slim

run:
	docker run --rm --volume "$(CURDIR)":/opt/app --env PYTHONPATH=/opt/app -w /opt/app $(IMAGE) python3 main.py words.txt yes

test:
	python3 -m pytest

lint:
	python3 -m ruff check .
