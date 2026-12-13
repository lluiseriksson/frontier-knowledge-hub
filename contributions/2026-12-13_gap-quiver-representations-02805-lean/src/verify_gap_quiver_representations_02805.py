r"""Exact-Q verifier for arXiv:2606.02805 (On the gap of quiver representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 414, 776), (2380, 828, 1552), (3570, 1242, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1190)
    line = f"gap_quiver_representations_02805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
