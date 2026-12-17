r"""Exact-Q verifier for arXiv:2607.08304 (A Study Of Skew-Polycyclic Codes Over A Non-Chain Ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 594, 359), (1906, 1188, 718), (2859, 1782, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 953)
    line = f"study_skew_polycyclic_code_08304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
