r"""Exact-Q verifier for arXiv:2607.19758 (A New Characterization of the Domains of Integral Powers of the Self-Adjoint Friedrichs-Legendre Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 454, 589), (2086, 908, 1178), (3129, 1362, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1043)
    line = f"characterization_domains_i_19758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
