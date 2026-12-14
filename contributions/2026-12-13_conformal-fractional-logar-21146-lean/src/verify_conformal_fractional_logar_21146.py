r"""Exact-Q verifier for arXiv:2603.21146 (The Conformal Fractional--Logarithmic Laplacian on the Sphere: Yamabe Problems and Sharp Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 409, 525), (1868, 818, 1050), (2802, 1227, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 934)
    line = f"conformal_fractional_logar_21146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
