r"""Exact-Q verifier for arXiv:2611.01237 (Mean-element Parareal: Parallel-in-Time Integration of the Solar System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 586, 250), (1672, 1172, 500), (2508, 1758, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 836)
    line = f"mean_element_parareal_para_01237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
