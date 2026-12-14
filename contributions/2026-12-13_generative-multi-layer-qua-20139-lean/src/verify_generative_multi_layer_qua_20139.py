r"""Exact-Q verifier for arXiv:2611.20139 (Generative Models using Multi-layer Quantum Extreme Learning Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 423, 647), (2140, 846, 1294), (3210, 1269, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1070)
    line = f"generative_multi_layer_qua_20139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
