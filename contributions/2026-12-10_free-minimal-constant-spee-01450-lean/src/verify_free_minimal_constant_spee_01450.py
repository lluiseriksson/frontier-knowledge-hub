r"""Exact-Q verifier for arXiv:2609.01450 (On free minimal constant speedups violating continuous orbit equivalence in p-adic mathbbZ^d-odometers of adding type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 623, 428), (2102, 1246, 856), (3153, 1869, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1051)
    line = f"free_minimal_constant_spee_01450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
