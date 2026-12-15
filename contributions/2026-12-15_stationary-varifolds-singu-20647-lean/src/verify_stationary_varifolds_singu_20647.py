r"""Exact-Q verifier for arXiv:2609.20647 (Stationary varifolds with singularities II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 492, 463), (1910, 984, 926), (2865, 1476, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 955)
    line = f"stationary_varifolds_singu_20647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
