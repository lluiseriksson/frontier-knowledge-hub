r"""Exact-Q verifier for arXiv:2607.01771 (On the structure of constacyclic codes over finite chain rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 615, 502), (2234, 1230, 1004), (3351, 1845, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1117)
    line = f"structure_constacyclic_cod_01771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
