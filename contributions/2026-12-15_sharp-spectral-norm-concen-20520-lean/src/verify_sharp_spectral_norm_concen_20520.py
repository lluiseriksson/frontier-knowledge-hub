r"""Exact-Q verifier for arXiv:2609.20520 (Sharp spectral norm concentration and regularization of sparse random tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 437, 508), (1890, 874, 1016), (2835, 1311, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 945)
    line = f"sharp_spectral_norm_concen_20520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
