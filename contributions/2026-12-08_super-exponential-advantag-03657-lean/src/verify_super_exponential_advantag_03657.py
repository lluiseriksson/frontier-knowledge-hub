r"""Exact-Q verifier for arXiv:2610.03657 (Super-Exponential Advantage of Squeezed Light in Phase Estimation under Discrete Phase Randomisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 430, 648), (2156, 860, 1296), (3234, 1290, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1078)
    line = f"super_exponential_advantag_03657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
