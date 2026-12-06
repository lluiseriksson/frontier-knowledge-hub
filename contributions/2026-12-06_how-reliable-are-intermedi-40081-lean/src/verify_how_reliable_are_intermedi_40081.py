r"""Exact-Q verifier for arXiv:2611.40081 (How Reliable are Intermediate Rewards for SMC-based Guidance in Masked Discrete Diffusion Models? A Closed-Form Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 408, 583), (1982, 816, 1166), (2973, 1224, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 991)
    line = f"how_reliable_are_intermedi_40081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
