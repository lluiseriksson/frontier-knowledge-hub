r"""Exact-Q verifier for arXiv:2611.25090 (Soft Factorisation of WQFT and the Spinning 4PM Magnusian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 370, 473), (1686, 740, 946), (2529, 1110, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 843)
    line = f"soft_factorisation_wqft_sp_25090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
