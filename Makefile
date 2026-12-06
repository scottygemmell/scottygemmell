.PHONY: build check release

build:
	python3 scripts/build_readme.py
	python3 scripts/build_assets.py
	python3 scripts/build_chronology.py
	python3 scripts/build_atlas.py
	python3 scripts/build_public_files.py

check:
	python3 scripts/build_readme.py --check
	python3 scripts/build_assets.py --check
	python3 scripts/build_chronology.py --check
	python3 scripts/build_atlas.py --check
	python3 scripts/build_public_files.py --check
	python3 scripts/validate_registry.py
	python3 scripts/check_secrets.py
	python3 scripts/browser_acceptance.py
	python3 -m unittest discover -s tests -v

release:
	python3 scripts/build_release_manifest.py
	python3 scripts/verify_release_manifest.py
