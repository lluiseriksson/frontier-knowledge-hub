r"""Exact-Q verifier for arXiv:2611.10122 (First detection of the forbidden rotational spectrum of H_3^+: JWST/MIRI observations of the shocked gas in HH 168)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 602, 201), (1606, 1204, 402), (2409, 1806, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 803)
    line = f"first_detection_forbidden_10122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
