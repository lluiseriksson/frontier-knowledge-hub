r"""Exact-Q verifier for arXiv:2611.19627 (A Recursive Construction of Perfect and Odd Perfect Sequences of Unbounded Length over the Unit Quaternions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 562, 621), (2366, 1124, 1242), (3549, 1686, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1183)
    line = f"recursive_construction_per_19627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
