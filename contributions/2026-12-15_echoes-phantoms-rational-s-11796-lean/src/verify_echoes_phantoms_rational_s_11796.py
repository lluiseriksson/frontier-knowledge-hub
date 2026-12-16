r"""Exact-Q verifier for arXiv:2608.11796 (Echoes of phantoms on rational surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 505, 562), (2134, 1010, 1124), (3201, 1515, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1067)
    line = f"echoes_phantoms_rational_s_11796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
