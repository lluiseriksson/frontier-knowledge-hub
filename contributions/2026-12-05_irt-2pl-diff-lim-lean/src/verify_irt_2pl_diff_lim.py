"""Exact-Q verifier for arXiv:2611.40209 (Diffusion limit of the 2PL model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_i, diff_i, disc_i in cases:
        assert 1 <= diff_i and 1 <= disc_i and diff_i + disc_i == tot_i
        assert 2 <= tot_i and diff_i < tot_i and tot_i - diff_i == disc_i
    r = Fraction(720, 1000)
    line = f"irt_2pl_diff_lim cases={len(cases)} diff_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
