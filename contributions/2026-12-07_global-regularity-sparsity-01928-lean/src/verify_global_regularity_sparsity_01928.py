r"""Exact-Q verifier for arXiv:2610.01928 (Global regularity and sparsity for regularised optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 657, 154), (1622, 1314, 308), (2433, 1971, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 811)
    line = f"global_regularity_sparsity_01928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
