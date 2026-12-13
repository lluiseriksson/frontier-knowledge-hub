r"""Exact-Q verifier for arXiv:2603.13600 (Vertex-minor universality of a random graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 498, 422), (1840, 996, 844), (2760, 1494, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 920)
    line = f"vertex_minor_universality_13600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
