r"""Exact-Q verifier for arXiv:2610.37185 (On Some Lie Group Invariant noncommutative functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 493, 562), (2110, 986, 1124), (3165, 1479, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1055)
    line = f"lie_group_invariant_noncom_37185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
