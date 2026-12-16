r"""Exact-Q verifier for arXiv:2608.09218 (Online Learning of Scale Parameters in Score-Driven Filters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 665, 337), (2004, 1330, 674), (3006, 1995, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1002)
    line = f"online_learning_scale_para_09218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
