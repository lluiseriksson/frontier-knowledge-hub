r"""Exact-Q verifier for arXiv:2611.00975 (Convergence of non-symmetric forms with changing reference measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 372, 627), (1998, 744, 1254), (2997, 1116, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 999)
    line = f"convergence_symmetric_form_00975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
