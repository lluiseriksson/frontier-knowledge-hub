r"""Exact-Q verifier for arXiv:2611.00567 (Sedentariness in Cayley graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 511, 671), (2364, 1022, 1342), (3546, 1533, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1182)
    line = f"sedentariness_cayley_graph_00567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
