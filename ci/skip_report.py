#!/usr/bin/env python3
# Print why optional-dependency-gated tests were skipped on this CI leg.
# The test suite skips tests with "<dep> is not installed" when an optional
# dependency is absent; this names the concrete reason for each one.
import importlib.util
import platform
import sys

leg = f"{sys.platform} {platform.machine()} CPython {sys.version_info[0]}.{sys.version_info[1]}"

REASONS = {
    "numpy": (
        "upstream test/requirements.txt installs numpy only when "
        '(platform_machine=="x86_64" or (platform_machine=="aarch64" and sys_platform=="linux")) '
        'and python_version<"3.12", and the musllinux test step deletes it; '
        "the numpy tests run on the manylinux x86_64, manylinux aarch64, macOS x86_64 and sdist legs"
    ),
    "pandas": (
        "pandas is not in upstream test/requirements.txt; this build installs it on the "
        "manylinux x86_64 and sdist legs, where the pandas tests run"
    ),
    "psutil": (
        "upstream test/requirements.txt installs psutil only when "
        '(sys_platform=="linux" or sys_platform=="macos") and platform_machine=="x86_64", '
        "and the musllinux test step deletes it; the psutil memory-growth tests run on the "
        "manylinux x86_64 and sdist legs"
    ),
    "pendulum": (
        "upstream test/requirements.txt installs pendulum only when "
        'sys_platform=="linux" and platform_machine=="x86_64" and python_version<"3.12" '
        "(and on musllinux CPython 3.8 it is removed because pendulum 3.0.0's own Rust "
        "extension segfaults on import); the pendulum tests run on the manylinux x86_64 "
        "3.8-3.11, musllinux x86_64 3.9-3.11 and sdist legs"
    ),
    "zoneinfo": "zoneinfo is not part of the CPython 3.8 standard library",
}

print(f"=== skip report ({leg}) ===")
missing = [dep for dep in REASONS if importlib.util.find_spec(dep) is None]
for dep in missing:
    print(f"SKIP REASON [{dep} not installed]: {REASONS[dep]}")
if not missing:
    print("all optional test dependencies installed; no dependency-gated skips")
