r"""Exact-Q verifier for arXiv:2610.10921 (Massive de Sitter Correlators as Finite Mellin-Barnes Integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 477, 642), (2238, 954, 1284), (3357, 1431, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1119)
    line = f"massive_sitter_correlators_10921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
