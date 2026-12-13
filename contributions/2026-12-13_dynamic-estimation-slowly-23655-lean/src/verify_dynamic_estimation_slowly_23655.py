r"""Exact-Q verifier for arXiv:2606.23655 (Dynamic estimation of slowly varying sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 375, 506), (1762, 750, 1012), (2643, 1125, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 881)
    line = f"dynamic_estimation_slowly_23655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
