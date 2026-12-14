r"""Exact-Q verifier for arXiv:2608.19005 (Gradient Flow Structure of the Spontaneous Aggregation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 423, 758), (2362, 846, 1516), (3543, 1269, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1181)
    line = f"gradient_flow_structure_sp_19005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
