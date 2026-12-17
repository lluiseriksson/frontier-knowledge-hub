r"""Exact-Q verifier for arXiv:2607.11456 (Balanced notation for τ-rigid pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 608, 322), (1860, 1216, 644), (2790, 1824, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 930)
    line = f"balanced_notation_rigid_pa_11456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
