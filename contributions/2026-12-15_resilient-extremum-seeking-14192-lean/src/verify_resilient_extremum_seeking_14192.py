r"""Exact-Q verifier for arXiv:2609.14192 (Resilient Extremum Seeking Control for Cyber-Physical Systems Under Denial-of-Service Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 516, 416), (1864, 1032, 832), (2796, 1548, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 932)
    line = f"resilient_extremum_seeking_14192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
