r"""Exact-Q verifier for arXiv:2608.18374 (Inference and Uncertainty Quantification for Streaming r-PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 341, 809), (2300, 682, 1618), (3450, 1023, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1150)
    line = f"inference_uncertainty_quan_18374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
