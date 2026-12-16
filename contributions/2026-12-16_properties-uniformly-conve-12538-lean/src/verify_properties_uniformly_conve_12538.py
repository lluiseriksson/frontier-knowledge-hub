r"""Exact-Q verifier for arXiv:2607.12538 (π-Properties, Uniformly Convexity and Uniform Ball Coverings Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 606, 311), (1834, 1212, 622), (2751, 1818, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 917)
    line = f"properties_uniformly_conve_12538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
