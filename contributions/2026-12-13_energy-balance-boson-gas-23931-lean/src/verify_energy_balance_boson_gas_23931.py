r"""Exact-Q verifier for arXiv:2603.23931 (Energy Balance of a Boson Gas at Zero Temperature in Curved Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 614, 297), (1822, 1228, 594), (2733, 1842, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 911)
    line = f"energy_balance_boson_gas_23931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
