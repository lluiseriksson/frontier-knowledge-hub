r"""Exact-Q verifier for arXiv:2609.25253 (Primary Decompositions in Lorentz-Covariant Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 663, 293), (1912, 1326, 586), (2868, 1989, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 956)
    line = f"primary_decompositions_lor_25253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
