# firmware/아카이브/ keeps the old firmware and its test_firmware.py for reference.
# It shares a module name with firmware/test_firmware.py, so collecting both makes
# `python -m pytest -q . firmware` stop with "import file mismatch".
collect_ignore = ["firmware/아카이브"]
