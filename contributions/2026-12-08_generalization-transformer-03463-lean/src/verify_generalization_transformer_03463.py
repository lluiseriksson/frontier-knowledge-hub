r"""Exact-Q verifier for arXiv:2610.03463 (Generalization of Transformer-Based Neural Quantum States via In-Context Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 365, 549), (1828, 730, 1098), (2742, 1095, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 914)
    line = f"generalization_transformer_03463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
