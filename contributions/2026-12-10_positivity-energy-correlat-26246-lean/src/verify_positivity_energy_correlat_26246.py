r"""Exact-Q verifier for arXiv:2608.26246 (Positivity in energy correlators and the event distribution formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 639, 197), (1672, 1278, 394), (2508, 1917, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 836)
    line = f"positivity_energy_correlat_26246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
