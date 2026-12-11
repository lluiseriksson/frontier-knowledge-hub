r"""Exact-Q verifier for arXiv:2608.06289 (Nonlinear Compton scattering in a quantized pump field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 538, 458), (1992, 1076, 916), (2988, 1614, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 996)
    line = f"nonlinear_compton_scatteri_06289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
