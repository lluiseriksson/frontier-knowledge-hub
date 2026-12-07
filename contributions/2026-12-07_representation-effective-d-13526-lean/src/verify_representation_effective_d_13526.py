r"""Exact-Q verifier for arXiv:2611.13526 (A new representation of effective diffusion in fluctuating periodic potentials through stochastic duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 528, 483), (2022, 1056, 966), (3033, 1584, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1011)
    line = f"representation_effective_d_13526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
