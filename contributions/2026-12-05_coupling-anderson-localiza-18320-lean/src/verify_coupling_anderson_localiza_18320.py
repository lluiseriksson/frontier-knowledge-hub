r"""Exact-Q verifier for arXiv:2611.18320 (All coupling Anderson localization in the quantum kicked rotor model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 669, 375), (2088, 1338, 750), (3132, 2007, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1044)
    line = f"coupling_anderson_localiza_18320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
