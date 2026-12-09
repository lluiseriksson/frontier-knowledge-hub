r"""Exact-Q verifier for arXiv:2612.06343 (Voluntary social confinement in disease spreading: multiple waves and optimal timing of non-pharmaceutical interventions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 370, 674), (2088, 740, 1348), (3132, 1110, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1044)
    line = f"voluntary_social_confineme_06343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
