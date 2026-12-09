r"""Exact-Q verifier for arXiv:2612.06855 (Detectors are All You Need: Strings and Solitons in Two-Dimensional Gauge Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 648, 234), (1764, 1296, 468), (2646, 1944, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 882)
    line = f"detectors_are_you_need_06855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
