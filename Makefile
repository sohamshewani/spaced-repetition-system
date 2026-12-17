all:
	@echo 'Running tests'
	make test

test:
	@echo 'Running unit tests'
	python3 -m unittest discover -s tests
	@echo 'Running test runner'
	python3 -m unittest tests/test_runner.py

install:
	@echo 'Installing dependencies'
	pip install -r requirements.txt

lint:
	@echo 'Running lint checks'
	flake8 src tests

.PHONY: all test install lint