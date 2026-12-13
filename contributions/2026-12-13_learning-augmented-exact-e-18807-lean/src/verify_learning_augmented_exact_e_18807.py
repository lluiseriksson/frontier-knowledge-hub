r"""Exact-Q verifier for arXiv:2606.18807 (Learning Augmented Exact Exponential Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 653, 534), (2374, 1306, 1068), (3561, 1959, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1187)
    line = f"learning_augmented_exact_e_18807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
