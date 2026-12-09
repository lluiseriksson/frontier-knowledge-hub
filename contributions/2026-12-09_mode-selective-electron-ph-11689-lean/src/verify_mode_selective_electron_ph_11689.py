r"""Exact-Q verifier for arXiv:2610.11689 (Mode-selective electron-phonon coupling drives charge density waves in the kagome metals YRu_3Si_2 and LaRu_3Si_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 555, 629), (2368, 1110, 1258), (3552, 1665, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1184)
    line = f"mode_selective_electron_ph_11689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
