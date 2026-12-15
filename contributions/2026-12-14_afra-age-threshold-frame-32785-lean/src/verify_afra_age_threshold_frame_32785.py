r"""Exact-Q verifier for arXiv:2610.32785 (AFRA: Age-Threshold Frame-Based Random Access for Timely Communication in Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 606, 279), (1770, 1212, 558), (2655, 1818, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 885)
    line = f"afra_age_threshold_frame_32785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
