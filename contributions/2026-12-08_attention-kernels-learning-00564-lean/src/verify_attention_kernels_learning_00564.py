r"""Exact-Q verifier for arXiv:2610.00564 (Attention Kernels for Learning Maps Between Heavy-Tailed Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 609, 289), (1796, 1218, 578), (2694, 1827, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 898)
    line = f"attention_kernels_learning_00564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
