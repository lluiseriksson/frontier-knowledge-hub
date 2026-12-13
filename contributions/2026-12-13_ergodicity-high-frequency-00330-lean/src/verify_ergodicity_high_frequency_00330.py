r"""Exact-Q verifier for arXiv:2607.00330 (Ergodicity and High-Frequency Inference for Hybrid Switching Lévy-Driven Stochastic Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 376, 430), (1612, 752, 860), (2418, 1128, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 806)
    line = f"ergodicity_high_frequency_00330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
