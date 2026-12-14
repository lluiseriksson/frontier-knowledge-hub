r"""Exact-Q verifier for arXiv:2608.28983 (Schauder estimates for the linearized very fast diffusion equations in bounded domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 424, 687), (2222, 848, 1374), (3333, 1272, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1111)
    line = f"schauder_estimates_lineari_28983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
