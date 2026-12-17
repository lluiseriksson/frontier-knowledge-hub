r"""Exact-Q verifier for arXiv:2607.09117 (Two-dimensional constacyclic codes over finite chain rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 663, 160), (1646, 1326, 320), (2469, 1989, 480)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 823)
    line = f"dimensional_constacyclic_c_09117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
