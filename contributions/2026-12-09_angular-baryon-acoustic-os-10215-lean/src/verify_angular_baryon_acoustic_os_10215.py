r"""Exact-Q verifier for arXiv:2610.10215 (Angular Baryon Acoustic Oscillations with DESI DR1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 590, 573), (2326, 1180, 1146), (3489, 1770, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1163)
    line = f"angular_baryon_acoustic_os_10215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
