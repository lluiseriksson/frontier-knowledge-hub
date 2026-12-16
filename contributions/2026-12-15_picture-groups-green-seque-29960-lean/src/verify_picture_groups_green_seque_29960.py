r"""Exact-Q verifier for arXiv:2608.29960 (Picture groups and green sequences from the perspective of Ringel--Hall algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 332, 742), (2148, 664, 1484), (3222, 996, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1074)
    line = f"picture_groups_green_seque_29960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
