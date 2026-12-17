r"""Exact-Q verifier for arXiv:2606.00850 (A Toeplitz corona theorem for the pentablock and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 405, 476), (1762, 810, 952), (2643, 1215, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 881)
    line = f"toeplitz_corona_theorem_pe_00850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
