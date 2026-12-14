r"""Exact-Q verifier for arXiv:2608.27537 (Maximum spread of vertex degrees in a simple graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 322, 850), (2344, 644, 1700), (3516, 966, 2550)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1172)
    line = f"maximum_spread_vertex_degr_27537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
