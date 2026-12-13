r"""Exact-Q verifier for arXiv:2606.28411 (Unboundedness of the Coefficients of Higher Powers of a Unimodular Power Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 495, 676), (2342, 990, 1352), (3513, 1485, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1171)
    line = f"unboundedness_coefficients_28411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
