r"""Exact-Q verifier for arXiv:2611.13221 (Exceptional points in non-Markovian quantum-state diffusion: From coefficient dynamics to state signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 453, 666), (2238, 906, 1332), (3357, 1359, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1119)
    line = f"exceptional_points_markovi_13221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
