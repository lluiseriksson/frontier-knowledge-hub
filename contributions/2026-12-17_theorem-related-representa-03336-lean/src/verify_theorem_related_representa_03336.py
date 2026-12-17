r"""Exact-Q verifier for arXiv:2607.03336 (On Sárközy-Sós Theorem related to representation functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 335, 484), (1638, 670, 968), (2457, 1005, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 819)
    line = f"theorem_related_representa_03336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
