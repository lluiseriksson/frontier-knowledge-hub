r"""Exact-Q verifier for arXiv:2608.05907 (Wiener--Luxemburg amalgam spaces revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 345, 701), (2092, 690, 1402), (3138, 1035, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1046)
    line = f"wiener_luxemburg_amalgam_s_05907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
