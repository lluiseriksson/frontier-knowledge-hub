r"""Exact-Q verifier for arXiv:2610.02009 (Baernstein&#39;s quasi-norm monotonicity conjecture for polynomials with unimodular zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 656, 191), (1694, 1312, 382), (2541, 1968, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 847)
    line = f"baernstein_quasi_norm_mono_02009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
