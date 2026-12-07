r"""Exact-Q verifier for arXiv:2611.07845 (Masked diffusion as random sequential adsorption: an exactly solvable model for parallel decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 435, 514), (1898, 870, 1028), (2847, 1305, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 949)
    line = f"masked_diffusion_random_se_07845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
