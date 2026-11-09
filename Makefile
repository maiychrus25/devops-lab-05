.PHONY: build test lint

build:
	python3 -c "import ast, pathlib; [ast.parse(path.read_text(), filename=str(path)) for folder in ('src', 'tests') for path in pathlib.Path(folder).rglob('*.py')]"
	@echo "Build succeeded"

test:
	PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m unittest discover -s tests -v

lint:
	PYTHONDONTWRITEBYTECODE=1 python3 -m tabnanny src tests
	node scripts/check-docs.js
