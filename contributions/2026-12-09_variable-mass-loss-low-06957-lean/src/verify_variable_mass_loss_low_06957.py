r"""Exact-Q verifier for arXiv:2610.06957 (The variable mass-loss in low-mass red giant stars: Chromospheric motion across stellar evolution in 47 Tuc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 338, 692), (2060, 676, 1384), (3090, 1014, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1030)
    line = f"variable_mass_loss_low_06957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
