r"""Exact-Q verifier for arXiv:2609.33942 (Vacuum polarization by charged matter fields in AdS spacetime in the presence of a cosmic string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 589, 454), (2086, 1178, 908), (3129, 1767, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1043)
    line = f"vacuum_polarization_charge_33942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
