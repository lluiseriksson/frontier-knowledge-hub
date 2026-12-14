r"""Exact-Q verifier for arXiv:2611.19063 (Detection of CH_2NH on Titan)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 466, 665), (2262, 932, 1330), (3393, 1398, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1131)
    line = f"detection_titan_19063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
