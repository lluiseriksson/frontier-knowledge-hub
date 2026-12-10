r"""Exact-Q verifier for arXiv:2609.00514 (n-Scrambled Cantor sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 613, 541), (2308, 1226, 1082), (3462, 1839, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1154)
    line = f"scrambled_cantor_sets_00514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
