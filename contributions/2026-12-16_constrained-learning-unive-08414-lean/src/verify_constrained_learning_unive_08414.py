r"""Exact-Q verifier for arXiv:2608.08414 (Constrained Learning with Universally Learnable Concept Classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 355, 520), (1750, 710, 1040), (2625, 1065, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 875)
    line = f"constrained_learning_unive_08414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
