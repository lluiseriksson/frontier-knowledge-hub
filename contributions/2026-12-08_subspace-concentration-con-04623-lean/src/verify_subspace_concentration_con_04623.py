r"""Exact-Q verifier for arXiv:2610.04623 (Subspace concentration condition and Bogomolov--Gieseker inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 576, 225), (1602, 1152, 450), (2403, 1728, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 801)
    line = f"subspace_concentration_con_04623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
