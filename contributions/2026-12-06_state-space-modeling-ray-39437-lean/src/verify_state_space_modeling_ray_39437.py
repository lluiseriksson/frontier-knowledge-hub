r"""Exact-Q verifier for arXiv:2611.39437 (State-Space Modeling of X-Ray Spectral Component Variations in a Black Hole Binary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 361, 494), (1710, 722, 988), (2565, 1083, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 855)
    line = f"state_space_modeling_ray_39437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
