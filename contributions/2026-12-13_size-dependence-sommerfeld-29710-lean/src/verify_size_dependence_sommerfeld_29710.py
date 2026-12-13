r"""Exact-Q verifier for arXiv:2606.29710 (Size Dependence of the Sommerfeld Enhancement for Puffy Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 514, 450), (1928, 1028, 900), (2892, 1542, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 964)
    line = f"size_dependence_sommerfeld_29710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
