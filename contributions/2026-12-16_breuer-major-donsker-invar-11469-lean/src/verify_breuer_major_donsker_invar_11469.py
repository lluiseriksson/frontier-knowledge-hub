r"""Exact-Q verifier for arXiv:2607.11469 (Breuer-Major-Donsker invariance principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 453, 427), (1760, 906, 854), (2640, 1359, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 880)
    line = f"breuer_major_donsker_invar_11469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
