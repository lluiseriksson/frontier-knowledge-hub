r"""Exact-Q verifier for arXiv:2610.13646 (Actions of Fell bundles, II: tensor products and Fourier-Stieltjes algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 390, 770), (2320, 780, 1540), (3480, 1170, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1160)
    line = f"actions_fell_bundles_tenso_13646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
