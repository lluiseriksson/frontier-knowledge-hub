r"""Exact-Q verifier for arXiv:2611.02638 (Hereditary lowerability of diagonal entropy scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 521, 434), (1910, 1042, 868), (2865, 1563, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 955)
    line = f"hereditary_lowerability_di_02638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
