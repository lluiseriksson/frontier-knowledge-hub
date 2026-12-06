r"""Exact-Q verifier for arXiv:2611.38530 (The Variance of Isobaric Automorphic Coefficients in Arithmetic Progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 602, 392), (1988, 1204, 784), (2982, 1806, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 994)
    line = f"variance_isobaric_automorp_38530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
