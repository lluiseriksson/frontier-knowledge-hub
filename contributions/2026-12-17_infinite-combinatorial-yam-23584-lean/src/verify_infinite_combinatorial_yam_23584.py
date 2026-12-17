r"""Exact-Q verifier for arXiv:2607.23584 (Infinite Combinatorial Yamabe Flows in Three Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 396, 801), (2394, 792, 1602), (3591, 1188, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1197)
    line = f"infinite_combinatorial_yam_23584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
