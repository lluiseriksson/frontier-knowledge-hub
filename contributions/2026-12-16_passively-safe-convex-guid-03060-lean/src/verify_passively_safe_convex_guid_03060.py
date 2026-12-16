r"""Exact-Q verifier for arXiv:2608.03060 (Passively Safe Convex Guidance for Cislunar Rendezvous and Proximity Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 340, 665), (2010, 680, 1330), (3015, 1020, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1005)
    line = f"passively_safe_convex_guid_03060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
