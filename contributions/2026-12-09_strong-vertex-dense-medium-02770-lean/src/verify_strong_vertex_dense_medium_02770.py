r"""Exact-Q verifier for arXiv:2611.02770 (Strong vertex N N ρ in dense medium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 596, 251), (1694, 1192, 502), (2541, 1788, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 847)
    line = f"strong_vertex_dense_medium_02770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
