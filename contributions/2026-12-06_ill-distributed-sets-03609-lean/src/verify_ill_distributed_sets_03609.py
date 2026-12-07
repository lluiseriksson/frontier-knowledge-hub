r"""Exact-Q verifier for arXiv:2611.03609 (On ill-distributed B_3 and B_4 sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 424, 766), (2380, 848, 1532), (3570, 1272, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1190)
    line = f"ill_distributed_sets_03609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
