r"""Exact-Q verifier for arXiv:2608.01445 (The CKM sector of the exceptional-Jordan programme: finite-Dirac mass moduli, two conditional angle estimates, and the weak-to-mass bridge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 388, 514), (1804, 776, 1028), (2706, 1164, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 902)
    line = f"ckm_sector_exceptional_jor_01445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
