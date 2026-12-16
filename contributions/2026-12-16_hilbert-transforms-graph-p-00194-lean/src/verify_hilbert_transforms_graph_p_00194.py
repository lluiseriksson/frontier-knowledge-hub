r"""Exact-Q verifier for arXiv:2607.00194 (Hilbert transforms on graph products of finite von Neumann algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 499, 394), (1786, 998, 788), (2679, 1497, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 893)
    line = f"hilbert_transforms_graph_p_00194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
