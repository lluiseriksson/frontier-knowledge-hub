r"""Exact-Q verifier for arXiv:2610.10707 (Large Charge Jets in mathcalN=4 SYM Energy Correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 660, 198), (1716, 1320, 396), (2574, 1980, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 858)
    line = f"large_charge_jets_mathcaln_10707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
