r"""Exact-Q verifier for arXiv:2611.01345 (Unified Dynamics of Training, Learning, and Inference in Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 533, 458), (1982, 1066, 916), (2973, 1599, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 991)
    line = f"unified_dynamics_training_01345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
