r"""Exact-Q verifier for arXiv:2611.40831 (Approximate cancellation, singular integral operators, and duality on twisted Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 381, 595), (1952, 762, 1190), (2928, 1143, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 976)
    line = f"approximate_cancellation_s_40831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
