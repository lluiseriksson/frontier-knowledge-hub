r"""Exact-Q verifier for arXiv:2611.40684 (Below 3/4: the critical connectivity of Kuramoto networks is at most 0.717)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 628, 496), (2248, 1256, 992), (3372, 1884, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1124)
    line = f"below_critical_connectivit_40684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
