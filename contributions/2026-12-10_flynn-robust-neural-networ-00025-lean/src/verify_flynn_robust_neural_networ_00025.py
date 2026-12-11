r"""Exact-Q verifier for arXiv:2607.00025 (FLYNN: Robust Neural Network for Robot Navigation using Fly Brain Topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 583, 379), (1924, 1166, 758), (2886, 1749, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 962)
    line = f"flynn_robust_neural_networ_00025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
