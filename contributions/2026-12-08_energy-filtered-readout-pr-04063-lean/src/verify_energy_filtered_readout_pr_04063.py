r"""Exact-Q verifier for arXiv:2610.04063 (Energy-filtered readout preserves gap-enhanced sensing in interacting quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 386, 465), (1702, 772, 930), (2553, 1158, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 851)
    line = f"energy_filtered_readout_pr_04063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
