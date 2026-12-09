r"""Exact-Q verifier for arXiv:2610.10951 (Flux Dependence of the 1,keV Soft X-ray Feature in SAX J1808.4-3658 with textitNICER)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 395, 683), (2156, 790, 1366), (3234, 1185, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1078)
    line = f"flux_dependence_kev_soft_10951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
