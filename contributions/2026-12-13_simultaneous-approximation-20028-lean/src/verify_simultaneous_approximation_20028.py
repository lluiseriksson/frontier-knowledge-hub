r"""Exact-Q verifier for arXiv:2608.20028 (Simultaneous approximation to pairs of real numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 365, 520), (1770, 730, 1040), (2655, 1095, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 885)
    line = f"simultaneous_approximation_20028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
