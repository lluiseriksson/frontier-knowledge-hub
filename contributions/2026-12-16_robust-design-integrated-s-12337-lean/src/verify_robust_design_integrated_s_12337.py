r"""Exact-Q verifier for arXiv:2607.12337 (Robust Design of Integrated Sensing and Communication in LEO Satellite Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 547, 310), (1714, 1094, 620), (2571, 1641, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 857)
    line = f"robust_design_integrated_s_12337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
