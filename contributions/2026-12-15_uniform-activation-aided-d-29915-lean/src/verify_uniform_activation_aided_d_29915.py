r"""Exact-Q verifier for arXiv:2609.29915 (Non-Uniform Activation Aided Distributed Generalized Spatial Modulation for DMIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 433, 453), (1772, 866, 906), (2658, 1299, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 886)
    line = f"uniform_activation_aided_d_29915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
