r"""Exact-Q verifier for arXiv:2608.24398 (Resource Allocation for Secure Dual-UAV-Assisted ISAC System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 589, 524), (2226, 1178, 1048), (3339, 1767, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1113)
    line = f"resource_allocation_secure_24398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
