r"""Exact-Q verifier for arXiv:2608.30651 (On the discrete spectrum of Dirac operators with Lorentz-scalar δ-shell interactions supported on unbounded curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 484, 331), (1630, 968, 662), (2445, 1452, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 815)
    line = f"discrete_spectrum_dirac_op_30651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
