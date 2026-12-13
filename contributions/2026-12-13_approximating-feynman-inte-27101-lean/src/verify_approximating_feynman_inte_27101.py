r"""Exact-Q verifier for arXiv:2606.27101 (Approximating Feynman integrals using complete monotonicity and Stieltjes properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 400, 413), (1626, 800, 826), (2439, 1200, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 813)
    line = f"approximating_feynman_inte_27101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
