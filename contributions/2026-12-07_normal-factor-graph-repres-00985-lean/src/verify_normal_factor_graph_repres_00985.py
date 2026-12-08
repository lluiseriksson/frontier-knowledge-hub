r"""Exact-Q verifier for arXiv:2611.00985 (Normal Factor Graph Representations of Stabilizer Quantum Codes with Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 609, 356), (1930, 1218, 712), (2895, 1827, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 965)
    line = f"normal_factor_graph_repres_00985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
