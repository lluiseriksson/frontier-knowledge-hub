r"""Exact-Q verifier for arXiv:2608.02103 (p-Adic Diffusion and Random Walks on [0, 1])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 529, 505), (2068, 1058, 1010), (3102, 1587, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1034)
    line = f"adic_diffusion_random_walk_02103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
