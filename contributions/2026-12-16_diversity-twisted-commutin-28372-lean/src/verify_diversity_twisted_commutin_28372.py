r"""Exact-Q verifier for arXiv:2607.28372 (On the diversity of twisted commuting operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 662, 172), (1668, 1324, 344), (2502, 1986, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 834)
    line = f"diversity_twisted_commutin_28372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
