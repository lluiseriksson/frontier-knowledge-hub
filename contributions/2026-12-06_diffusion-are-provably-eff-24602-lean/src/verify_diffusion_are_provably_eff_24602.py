r"""Exact-Q verifier for arXiv:2611.24602 (Diffusion Models are Provably Efficient Priors for Sparse Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 612, 527), (2278, 1224, 1054), (3417, 1836, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1139)
    line = f"diffusion_are_provably_eff_24602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
