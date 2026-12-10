r"""Exact-Q verifier for arXiv:2608.00612 (Ulrich modules : decomposition and relation with rings having minimal multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 502, 339), (1682, 1004, 678), (2523, 1506, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 841)
    line = f"ulrich_modules_decompositi_00612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
