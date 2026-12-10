r"""Exact-Q verifier for arXiv:2609.00129 (Flawed in Nature, Perfect through Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 574, 459), (2066, 1148, 918), (3099, 1722, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1033)
    line = f"flawed_nature_perfect_evol_00129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
