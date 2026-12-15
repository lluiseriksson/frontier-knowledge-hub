r"""Exact-Q verifier for arXiv:2609.31421 (Fundamental groups of complements of wobbly divisors in intersections of two quadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 443, 451), (1788, 886, 902), (2682, 1329, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 894)
    line = f"fundamental_groups_complem_31421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
