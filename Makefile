.PHONY: build check

build:
	python3 scripts/build_readme.py
	python3 scripts/build_assets.py
	python3 scripts/build_atlas.py

check:
	python3 scripts/build_readme.py --check
	python3 scripts/build_assets.py --check
	python3 scripts/build_atlas.py --check
	python3 scripts/validate_registry.py
	python3 scripts/check_secrets.py
