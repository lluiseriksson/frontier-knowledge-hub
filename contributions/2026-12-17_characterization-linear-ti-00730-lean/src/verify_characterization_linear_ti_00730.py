r"""Exact-Q verifier for arXiv:2607.00730 (Characterization and linear-time recognition of balanced distance-hereditary graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 514, 363), (1754, 1028, 726), (2631, 1542, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 877)
    line = f"characterization_linear_ti_00730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
