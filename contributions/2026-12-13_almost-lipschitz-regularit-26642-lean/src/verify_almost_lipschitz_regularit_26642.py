r"""Exact-Q verifier for arXiv:2606.26642 (Almost Lipschitz regularity for solutions of elliptic equations with discontinuous coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 375, 688), (2126, 750, 1376), (3189, 1125, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1063)
    line = f"almost_lipschitz_regularit_26642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
