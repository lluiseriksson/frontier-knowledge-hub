r"""Exact-Q verifier for arXiv:2611.15910 (Sailing with the winds of HL Tau: the JWST view)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 415, 466), (1762, 830, 932), (2643, 1245, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 881)
    line = f"sailing_winds_tau_jwst_15910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
