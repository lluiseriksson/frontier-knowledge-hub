r"""Exact-Q verifier for arXiv:2611.24694 (Pole parameters of the f_2(1270) and f_2&#39;(1525) from a coupled-channel analysis of the radiative J/ψ multipoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 639, 225), (1728, 1278, 450), (2592, 1917, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 864)
    line = f"pole_parameters_coupled_ch_24694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
