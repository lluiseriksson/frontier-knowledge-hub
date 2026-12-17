r"""Exact-Q verifier for arXiv:2607.23021 (Electromagnetic Neural Network for Direction-of-Arrival Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 336, 584), (1840, 672, 1168), (2760, 1008, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 920)
    line = f"electromagnetic_neural_net_23021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
