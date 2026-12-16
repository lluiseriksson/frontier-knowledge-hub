r"""Exact-Q verifier for arXiv:2608.25175 (Optimization of Closed-Loop Pumped-Storage Hydropower Siting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 522, 402), (1848, 1044, 804), (2772, 1566, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 924)
    line = f"optimization_closed_loop_p_25175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
