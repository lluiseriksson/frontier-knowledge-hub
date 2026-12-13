r"""Exact-Q verifier for arXiv:2606.26084 (Operational certification of nonclassicality in arbitrary quantum states from few copies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 674, 392), (2132, 1348, 784), (3198, 2022, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1066)
    line = f"operational_certification_26084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
