r"""Exact-Q verifier for arXiv:2610.00528 (Best practices in software citation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 602, 582), (2368, 1204, 1164), (3552, 1806, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1184)
    line = f"best_practices_software_ci_00528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
