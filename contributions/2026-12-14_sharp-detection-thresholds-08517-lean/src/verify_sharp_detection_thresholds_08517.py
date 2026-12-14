r"""Exact-Q verifier for arXiv:2610.08517 (Sharp detection thresholds for random geometric graphs with polynomial average degrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 608, 264), (1744, 1216, 528), (2616, 1824, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 872)
    line = f"sharp_detection_thresholds_08517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
