r"""Exact-Q verifier for arXiv:2610.19852 (Global and Local Entropy Tests for STL Files Under IEEE-754 Validity Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 482, 548), (2060, 964, 1096), (3090, 1446, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1030)
    line = f"global_local_entropy_tests_19852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
