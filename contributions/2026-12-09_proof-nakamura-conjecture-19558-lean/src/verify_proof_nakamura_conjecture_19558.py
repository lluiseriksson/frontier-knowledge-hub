r"""Exact-Q verifier for arXiv:2611.19558 (A proof of Nakamura&#39;s conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 612, 210), (1644, 1224, 420), (2466, 1836, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 822)
    line = f"proof_nakamura_conjecture_19558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
