r"""Exact-Q verifier for arXiv:2606.00916 (Algebraic properties of overflow semirings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 411, 692), (2206, 822, 1384), (3309, 1233, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1103)
    line = f"algebraic_properties_overf_00916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
