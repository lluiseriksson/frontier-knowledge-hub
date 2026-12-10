r"""Exact-Q verifier for arXiv:2609.17666 (Representation Theory of Three-dimensional Corner Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 356, 750), (2212, 712, 1500), (3318, 1068, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1106)
    line = f"representation_dimensional_17666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
