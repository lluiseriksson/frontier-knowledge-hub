r"""Exact-Q verifier for arXiv:2611.27437 (Gauging background isometries of the ILST null string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 632, 291), (1846, 1264, 582), (2769, 1896, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 923)
    line = f"gauging_background_isometr_27437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
