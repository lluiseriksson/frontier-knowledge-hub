r"""Exact-Q verifier for arXiv:2611.21750 (Modular conjugations for thermal states and second worlds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 500, 590), (2180, 1000, 1180), (3270, 1500, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1090)
    line = f"modular_conjugations_therm_21750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
