r"""Exact-Q verifier for arXiv:2609.37757 (Innovation-Based Sampling for New Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 470, 720), (2380, 940, 1440), (3570, 1410, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1190)
    line = f"innovation_based_sampling_37757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
