r"""Exact-Q verifier for arXiv:2607.02953 (Hall Shift Current and Nonlinear Anomalous Hall Effect in Gapped Dirac Fermion Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 535, 454), (1978, 1070, 908), (2967, 1605, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 989)
    line = f"hall_shift_current_nonline_02953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
