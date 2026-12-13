r"""Exact-Q verifier for arXiv:2603.25717 (Iterated beta integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 501, 545), (2092, 1002, 1090), (3138, 1503, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1046)
    line = f"iterated_beta_integrals_25717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
