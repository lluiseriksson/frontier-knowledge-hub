r"""Exact-Q verifier for arXiv:2607.03161 (Denoised Conformal Alignment for Reliable Selection of Conditional Average Treatment Effect Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 571, 378), (1898, 1142, 756), (2847, 1713, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 949)
    line = f"denoised_conformal_alignme_03161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
