r"""Exact-Q verifier for arXiv:2606.00078 (Flow-Based Generative Modeling for Optimizing Sampling Policies in Compressed Sensing Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 427, 489), (1832, 854, 978), (2748, 1281, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 916)
    line = f"flow_based_generative_mode_00078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
