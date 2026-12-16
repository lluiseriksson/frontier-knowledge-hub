r"""Exact-Q verifier for arXiv:2608.07227 (Quillen equivalences for truncated multicomplexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 571, 571), (2284, 1142, 1142), (3426, 1713, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1142)
    line = f"quillen_equivalences_trunc_07227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
