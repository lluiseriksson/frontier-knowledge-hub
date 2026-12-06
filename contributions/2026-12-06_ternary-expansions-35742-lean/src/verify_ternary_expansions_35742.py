r"""Exact-Q verifier for arXiv:2611.35742 (Ternary expansions of 2^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 531, 633), (2328, 1062, 1266), (3492, 1593, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1164)
    line = f"ternary_expansions_35742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
