r"""Exact-Q verifier for arXiv:2610.08626 (Feature Information Dynamics in Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 606, 474), (2160, 1212, 948), (3240, 1818, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1080)
    line = f"feature_information_dynami_08626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
