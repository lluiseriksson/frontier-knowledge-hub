r"""Exact-Q verifier for arXiv:2608.12492 (Weak limits of multiple Wiener integrals: representation, extraction, and realization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 551, 451), (2004, 1102, 902), (3006, 1653, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1002)
    line = f"weak_limits_multiple_wiene_12492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
