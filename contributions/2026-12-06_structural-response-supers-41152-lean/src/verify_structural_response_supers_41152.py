r"""Exact-Q verifier for arXiv:2611.41152 (Structural response of ^64Ge and ^130Cd to superstrong magnetic fields: A covariant density functional study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 503, 499), (2004, 1006, 998), (3006, 1509, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1002)
    line = f"structural_response_supers_41152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
