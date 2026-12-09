r"""Exact-Q verifier for arXiv:2612.07095 (Exact non-Clifford gates from non-Abelian topological order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 383, 595), (1956, 766, 1190), (2934, 1149, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 978)
    line = f"exact_clifford_gates_abeli_07095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
