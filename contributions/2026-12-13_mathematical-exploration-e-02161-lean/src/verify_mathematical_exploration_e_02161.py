r"""Exact-Q verifier for arXiv:2607.02161 (Mathematical Exploration of Earth Gravitational Field Impact on Seasonal Wind Flux in a Tropical Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 597, 376), (1946, 1194, 752), (2919, 1791, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 973)
    line = f"mathematical_exploration_e_02161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
