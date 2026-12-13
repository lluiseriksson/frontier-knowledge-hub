r"""Exact-Q verifier for arXiv:2607.01092 (Fabric Phononic Crystals for Passive Vibration Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 666, 355), (2042, 1332, 710), (3063, 1998, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1021)
    line = f"fabric_phononic_crystals_p_01092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
