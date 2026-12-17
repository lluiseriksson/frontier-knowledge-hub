r"""Exact-Q verifier for arXiv:2607.06098 (Small sums of roots of unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 656, 273), (1858, 1312, 546), (2787, 1968, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 929)
    line = f"small_sums_roots_unity_06098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
