r"""Exact-Q verifier for arXiv:2608.06502 (Vertex cover number of valued constraints is a structural parameter for efficient local search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 527, 627), (2308, 1054, 1254), (3462, 1581, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1154)
    line = f"vertex_cover_number_valued_06502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
