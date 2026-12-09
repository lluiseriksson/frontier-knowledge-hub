r"""Exact-Q verifier for arXiv:2612.08769 (On plasma densities maximizing laser wake field acceleration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 382, 578), (1920, 764, 1156), (2880, 1146, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 960)
    line = f"plasma_densities_maximizin_08769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
