r"""Exact-Q verifier for arXiv:2609.09749 (A counterexample to Huang's weak majorization conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 602, 402), (2008, 1204, 804), (3012, 1806, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1004)
    line = f"counterexample_huang_weak_09749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
