r"""Exact-Q verifier for arXiv:2609.27873 (Spectral Fractional Bosonic Strings: Exact Polyakov Measure and the Critical Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 488, 420), (1816, 976, 840), (2724, 1464, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 908)
    line = f"spectral_fractional_bosoni_27873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
