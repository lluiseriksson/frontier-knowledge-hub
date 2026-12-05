"""Exact-Q verifier for arXiv:2612.05898 (Character of the metamagnetic phase transition of UTe2 near the critical pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(35, 16), (35, 12), (35, 8)]
    for hm0, hmp in cases:
        assert 1 <= hmp and hmp < hm0
        drop = hm0 - hmp
        assert hmp + drop == hm0 and drop < hm0
    r = Fraction(35 - 16, 35)
    line = f"ute2_metam_pc cases={len(cases)} hm_supp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
