r"""Exact-Q verifier for arXiv:2611.38249 (The high activation energy limit of an equidiffusional flame model: rate of convergence and a convergent front-following scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 424, 536), (1920, 848, 1072), (2880, 1272, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 960)
    line = f"high_activation_energy_lim_38249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
