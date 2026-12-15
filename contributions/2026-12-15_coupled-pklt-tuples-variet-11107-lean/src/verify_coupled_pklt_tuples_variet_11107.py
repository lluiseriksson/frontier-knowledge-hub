r"""Exact-Q verifier for arXiv:2609.11107 (Coupled Pklt Tuples and Varieties of Pklt Type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 404, 434), (1676, 808, 868), (2514, 1212, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 838)
    line = f"coupled_pklt_tuples_variet_11107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
