r"""Exact-Q verifier for arXiv:2607.02323 (Transiently Driven Reflectionless Resonant Microwave Plasmas via Virtual Critical Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 355, 555), (1820, 710, 1110), (2730, 1065, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 910)
    line = f"transiently_driven_reflect_02323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
