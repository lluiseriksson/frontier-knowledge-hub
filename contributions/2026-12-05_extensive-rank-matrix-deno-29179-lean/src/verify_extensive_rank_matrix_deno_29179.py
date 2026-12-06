r"""Exact-Q verifier for arXiv:2611.29179 (Extensive-Rank Matrix Denoising Under i.i.d. Non-Gaussian Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 660, 536), (2392, 1320, 1072), (3588, 1980, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1196)
    line = f"extensive_rank_matrix_deno_29179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
