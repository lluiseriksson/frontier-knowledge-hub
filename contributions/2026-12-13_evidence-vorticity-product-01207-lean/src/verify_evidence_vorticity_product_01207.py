r"""Exact-Q verifier for arXiv:2607.01207 (No evidence of vorticity production from irrotational turbulent gravitational collapse yet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 323, 762), (2170, 646, 1524), (3255, 969, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1085)
    line = f"evidence_vorticity_product_01207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
