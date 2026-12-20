.PHONY: verify lean pdf

verify:
	python3 proof/verify_A403386.py

lean:
	cd lean/A403386 && lake build
	cd lean/A403386 && lake env lean A403386/CheckAxioms.lean

pdf:
	tectonic -X compile paper/main.tex
