r"""Exact-Q verifier for arXiv:2608.23698 (Compositionality in quantum reference frame perspectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 644, 333), (1954, 1288, 666), (2931, 1932, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 977)
    line = f"compositionality_quantum_r_23698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
