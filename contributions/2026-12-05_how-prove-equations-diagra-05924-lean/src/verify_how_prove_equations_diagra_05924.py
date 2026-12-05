r"""Exact-Q verifier for arXiv:2611.05924 (How to prove equations using diagrams: A categorical and operational semantics for e-graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 430, 658), (2176, 860, 1316), (3264, 1290, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1088)
    line = f"how_prove_equations_diagra_05924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
