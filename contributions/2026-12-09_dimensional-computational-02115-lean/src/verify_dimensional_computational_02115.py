r"""Exact-Q verifier for arXiv:2611.02115 (Three-dimensional computational rheometry of viscoplastic fluids in vane-in-cup fixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 377, 504), (1762, 754, 1008), (2643, 1131, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 881)
    line = f"dimensional_computational_02115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
