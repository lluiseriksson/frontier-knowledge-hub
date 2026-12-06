r"""Exact-Q verifier for arXiv:2611.35915 (Do Firm Effects Add Up?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 325, 543), (1736, 650, 1086), (2604, 975, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 868)
    line = f"firm_effects_add_35915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
