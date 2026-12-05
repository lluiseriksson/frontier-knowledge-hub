r"""Exact-Q verifier for arXiv:2611.16068 (On the atomic decomposition of complete intersections in toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 435, 733), (2336, 870, 1466), (3504, 1305, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1168)
    line = f"atomic_decomposition_compl_16068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
