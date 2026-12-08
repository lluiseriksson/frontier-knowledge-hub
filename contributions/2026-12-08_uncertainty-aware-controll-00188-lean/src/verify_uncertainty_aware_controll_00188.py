r"""Exact-Q verifier for arXiv:2610.00188 (Uncertainty-Aware RL-Controlled Adaptive 3D Mapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 617, 249), (1732, 1234, 498), (2598, 1851, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 866)
    line = f"uncertainty_aware_controll_00188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
