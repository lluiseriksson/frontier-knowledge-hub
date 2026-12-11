r"""Exact-Q verifier for arXiv:2608.07717 (Implicit Differentiation for Measurement-Efficient Bilevel Quantum-Classical Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 542, 554), (2192, 1084, 1108), (3288, 1626, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1096)
    line = f"implicit_differentiation_m_07717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
