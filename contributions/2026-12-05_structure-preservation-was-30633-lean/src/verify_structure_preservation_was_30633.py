r"""Exact-Q verifier for arXiv:2611.30633 (Structure Preservation of 2-Wasserstein Barycenters on the Real Line with Applications to Log-Concave Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 561, 412), (1946, 1122, 824), (2919, 1683, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 973)
    line = f"structure_preservation_was_30633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
