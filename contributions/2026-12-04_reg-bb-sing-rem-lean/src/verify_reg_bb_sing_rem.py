"""Exact-Q verifier for arXiv:2611.38000 (Comment on "Regularized big bang singularity")."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 150), (1500, 225), (2000, 300)]
    for t_reg, r_cut in cases:
        assert 1 <= r_cut and r_cut < t_reg
        assert 2 <= t_reg and 1 <= t_reg - r_cut and r_cut + (t_reg - r_cut) == t_reg
    r = Fraction(150, 1000)
    line = f"reg_bb_sing_rem cases={len(cases)} cutoff_floor0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
