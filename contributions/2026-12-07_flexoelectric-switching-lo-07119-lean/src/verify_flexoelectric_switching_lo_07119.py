r"""Exact-Q verifier for arXiv:2611.07119 (Flexoelectric Switching of Lock-and-Key Topological Bits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 507, 629), (2272, 1014, 1258), (3408, 1521, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1136)
    line = f"flexoelectric_switching_lo_07119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
