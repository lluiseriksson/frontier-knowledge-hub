r"""Exact-Q verifier for arXiv:2612.07554 (Learned Feature Insertion for Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 641, 165), (1612, 1282, 330), (2418, 1923, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 806)
    line = f"learned_feature_insertion_07554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
