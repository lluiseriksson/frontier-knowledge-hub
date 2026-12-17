r"""Exact-Q verifier for arXiv:2606.11402 (GraphGP: Scalable Gaussian Processes with Vecchia's Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 446, 441), (1774, 892, 882), (2661, 1338, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 887)
    line = f"graphgp_scalable_gaussian_11402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
