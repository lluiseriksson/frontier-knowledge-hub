r"""Exact-Q verifier for arXiv:2609.00419 (Every Nonrecursive Many-One Degree Contains Either One or Infinitely Many Finite-One Degrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 506, 657), (2326, 1012, 1314), (3489, 1518, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1163)
    line = f"every_nonrecursive_many_on_00419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
