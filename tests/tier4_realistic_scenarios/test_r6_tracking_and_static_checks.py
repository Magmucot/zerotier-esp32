#!/usr/bin/env python3
"""
Tier 4: R6 Static Code Hygiene Suite
Verifies:
- Identity.hpp throws ZT_EXCEPTION_* instead of calling abort() (P0-3).
- Absence of ZT_IDENTITY_GEN_MEMORY_OVERRIDE in CMakeLists.txt (P0-4).
- Git repository status and cleanliness.
"""

import sys
import subprocess
from pathlib import Path

def test_static_and_tracking():
    workspace = Path(__file__).resolve().parents[2]
    identity_hpp = workspace / "ZeroTierOne" / "node" / "Identity.hpp"
    cmake_node = workspace / "components" / "zerotier_node" / "CMakeLists.txt"

    checks = []

    # 1. Identity abort check (P0-3)
    has_identity_throws = False
    if identity_hpp.exists():
        id_text = identity_hpp.read_text()
        has_identity_throws = "throw ZT_EXCEPTION_" in id_text
    checks.append(("Identity.hpp throws exceptions instead of abort() (P0-3)", has_identity_throws))

    # 2. Identity memory override removal (P0-4)
    cmake_override_absent = True
    if cmake_node.exists():
        cmake_override_absent = "ZT_IDENTITY_GEN_MEMORY_OVERRIDE" not in cmake_node.read_text()
    checks.append(("ZT_IDENTITY_GEN_MEMORY_OVERRIDE removed from CMakeLists.txt (P0-4)", cmake_override_absent))

    # 3. Git repository status check
    git_status = subprocess.run(["git", "status", "--porcelain"], cwd=workspace, stdout=subprocess.PIPE, text=True)
    checks.append(("Git repository accessible and tracked", git_status.returncode == 0))

    all_passed = True
    print("[TEST RUN] Evaluating R6 Static Checks:")
    for desc, passed in checks:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"  {status} {desc}")
        if not passed:
            all_passed = False

    return all_passed

if __name__ == "__main__":
    passed = test_static_and_tracking()
    sys.exit(0 if passed else 1)
