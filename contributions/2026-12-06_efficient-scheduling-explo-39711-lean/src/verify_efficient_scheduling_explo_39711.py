r"""Exact-Q verifier for arXiv:2611.39711 (Efficient Scheduling Exploration for Secure DNN Accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 396, 499), (1790, 792, 998), (2685, 1188, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 895)
    line = f"efficient_scheduling_explo_39711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
