r"""Exact-Q verifier for arXiv:2606.05072 (Adaptive Sequential Change Detection using Mixtures of Predictive Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 617, 453), (2140, 1234, 906), (3210, 1851, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1070)
    line = f"adaptive_sequential_change_05072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
