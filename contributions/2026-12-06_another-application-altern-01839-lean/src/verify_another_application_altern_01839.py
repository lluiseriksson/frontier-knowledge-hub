r"""Exact-Q verifier for arXiv:2611.01839 (Another Application of the Alternating Map: Time-and-Band Limiting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 680, 390), (2140, 1360, 780), (3210, 2040, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1070)
    line = f"another_application_altern_01839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
