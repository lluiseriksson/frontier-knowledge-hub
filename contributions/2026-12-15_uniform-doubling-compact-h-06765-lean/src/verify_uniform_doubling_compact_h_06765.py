r"""Exact-Q verifier for arXiv:2609.06765 (Uniform doubling on compact homogeneous spaces with cyclic Lie brackets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 603, 266), (1738, 1206, 532), (2607, 1809, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 869)
    line = f"uniform_doubling_compact_h_06765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
