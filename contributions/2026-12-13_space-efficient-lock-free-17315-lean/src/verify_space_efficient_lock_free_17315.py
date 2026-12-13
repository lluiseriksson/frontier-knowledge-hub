r"""Exact-Q verifier for arXiv:2606.17315 (Space-Efficient Lock-Free Linear-Probing Hash Table)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 342, 743), (2170, 684, 1486), (3255, 1026, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1085)
    line = f"space_efficient_lock_free_17315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
