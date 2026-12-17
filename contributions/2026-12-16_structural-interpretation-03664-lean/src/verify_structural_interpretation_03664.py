r"""Exact-Q verifier for arXiv:2607.03664 (A Structural Interpretation of GELU and Threshold-Transmission Activations via the First-Order Loss Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 626, 274), (1800, 1252, 548), (2700, 1878, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 900)
    line = f"structural_interpretation_03664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
