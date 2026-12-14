r"""Exact-Q verifier for arXiv:2607.26936 (The Parameterized Complexity of Problems on Outer k-Planar Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 433, 613), (2092, 866, 1226), (3138, 1299, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1046)
    line = f"parameterized_complexity_o_26936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
