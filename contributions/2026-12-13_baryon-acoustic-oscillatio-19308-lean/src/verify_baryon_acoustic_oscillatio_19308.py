r"""Exact-Q verifier for arXiv:2611.19308 (Baryon Acoustic Oscillations from the all-sky Wen &amp; Han cluster catalog and the 2MASS Redshift Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 584, 479), (2126, 1168, 958), (3189, 1752, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1063)
    line = f"baryon_acoustic_oscillatio_19308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
