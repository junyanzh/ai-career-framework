.PHONY: test verify privacy

test:
	python3 -m unittest discover -s tests

verify:
	python3 tools/verify_workspace.py workspace-template
	python3 tools/verify_workspace.py examples/fictional-career-workspace/lin-keen --profile example
	python3 tools/verify_workspace.py examples/fictional-career-workspace/chen-pinyu --profile example

privacy:
	python3 tools/privacy_scan.py .
