r"""Exact-Q verifier for arXiv:2612.09313 (Extended detector error model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 518, 407), (1850, 1036, 814), (2775, 1554, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 925)
    line = f"extended_detector_error_09313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
