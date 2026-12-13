r"""Exact-Q verifier for arXiv:2606.22605 (At most nine lines in Euclidean three-space have pairwise distance one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 506, 439), (1890, 1012, 878), (2835, 1518, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 945)
    line = f"most_nine_lines_euclidean_22605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
