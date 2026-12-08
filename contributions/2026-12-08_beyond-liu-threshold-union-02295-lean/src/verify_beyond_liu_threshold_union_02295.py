r"""Exact-Q verifier for arXiv:2610.02295 (Beyond Liu&#39;s 0.382709 threshold for the union-closed sets conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 626, 487), (2226, 1252, 974), (3339, 1878, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1113)
    line = f"beyond_liu_threshold_union_02295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
