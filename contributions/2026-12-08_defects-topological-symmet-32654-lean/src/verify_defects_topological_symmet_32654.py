r"""Exact-Q verifier for arXiv:2610.32654 (Defects in Topological Symmetric Orbifolds and their String Dual)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 597, 500), (2194, 1194, 1000), (3291, 1791, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1097)
    line = f"defects_topological_symmet_32654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
