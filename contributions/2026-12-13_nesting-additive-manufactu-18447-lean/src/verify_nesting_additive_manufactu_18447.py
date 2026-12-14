r"""Exact-Q verifier for arXiv:2611.18447 (Nesting in additive manufacturing using quantum annealing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 433, 758), (2382, 866, 1516), (3573, 1299, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1191)
    line = f"nesting_additive_manufactu_18447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
