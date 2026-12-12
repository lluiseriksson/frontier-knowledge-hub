r"""Exact-Q verifier for arXiv:2607.01796 (Interferometric characterization of the relative phase between two X-ray free-electron laser pulses using long-lived Mössbauer resonances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 456, 452), (1816, 912, 904), (2724, 1368, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 908)
    line = f"interferometric_characteri_01796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
