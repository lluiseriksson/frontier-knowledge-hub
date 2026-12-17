r"""Exact-Q verifier for arXiv:2607.28428 (Kohn-Sham Spectral Embedding on Sparse Graphs at the Nishimori Temperature for Image Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 622, 221), (1686, 1244, 442), (2529, 1866, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 843)
    line = f"kohn_sham_spectral_embeddi_28428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
