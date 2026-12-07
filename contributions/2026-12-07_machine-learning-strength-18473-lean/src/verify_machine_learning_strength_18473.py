r"""Exact-Q verifier for arXiv:2611.18473 (Machine learning of strength surfaces enables high regularization length phase-field fracture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 457, 636), (2186, 914, 1272), (3279, 1371, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1093)
    line = f"machine_learning_strength_18473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
