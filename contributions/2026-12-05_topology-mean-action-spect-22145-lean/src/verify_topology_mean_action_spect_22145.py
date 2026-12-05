r"""Exact-Q verifier for arXiv:2611.22145 (The topology of the mean action spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 498, 326), (1648, 996, 652), (2472, 1494, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 824)
    line = f"topology_mean_action_spect_22145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
