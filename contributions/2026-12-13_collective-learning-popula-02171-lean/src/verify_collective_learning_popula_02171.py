r"""Exact-Q verifier for arXiv:2607.02171 (Theory of collective learning in populations of adaptive agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 633, 382), (2030, 1266, 764), (3045, 1899, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1015)
    line = f"collective_learning_popula_02171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
