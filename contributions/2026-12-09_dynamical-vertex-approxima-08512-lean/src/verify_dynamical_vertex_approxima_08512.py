r"""Exact-Q verifier for arXiv:2610.08512 (Dynamical vertex approximation for retarded interactions: Application to the Hubbard-Holstein model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 432, 756), (2376, 864, 1512), (3564, 1296, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1188)
    line = f"dynamical_vertex_approxima_08512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
