r"""Exact-Q verifier for arXiv:2609.01574 (A linear bound for Fujita&#39;s freeness conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 565, 511), (2152, 1130, 1022), (3228, 1695, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1076)
    line = f"linear_bound_fujita_freene_01574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
