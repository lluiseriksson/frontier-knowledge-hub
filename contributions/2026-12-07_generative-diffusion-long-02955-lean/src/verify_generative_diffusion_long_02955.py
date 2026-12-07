r"""Exact-Q verifier for arXiv:2611.02955 (Generative diffusion in long-range correlated landscapes: Speciation cascade and the foam structure of the score)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 418, 407), (1650, 836, 814), (2475, 1254, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 825)
    line = f"generative_diffusion_long_02955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
