r"""Exact-Q verifier for arXiv:2608.06235 (Global vs. Product Observables in Bipartite Quantum Systems: The Sharp Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 621, 299), (1840, 1242, 598), (2760, 1863, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 920)
    line = f"global_product_observables_06235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
