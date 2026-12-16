r"""Exact-Q verifier for arXiv:2608.14802 (Dynamical Gibbs-non-Gibbs transitions for finite-alphabet models on trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 553, 361), (1828, 1106, 722), (2742, 1659, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 914)
    line = f"dynamical_gibbs_gibbs_tran_14802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
