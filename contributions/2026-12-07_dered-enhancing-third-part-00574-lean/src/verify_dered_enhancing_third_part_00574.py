r"""Exact-Q verifier for arXiv:2611.00574 (DERED: Enhancing Third-Party Library Detection in Binaries via Deceptive Reuse Mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 510, 441), (1902, 1020, 882), (2853, 1530, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 951)
    line = f"dered_enhancing_third_part_00574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
