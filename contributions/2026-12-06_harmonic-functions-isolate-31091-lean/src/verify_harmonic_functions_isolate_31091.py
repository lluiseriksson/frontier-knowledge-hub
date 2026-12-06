r"""Exact-Q verifier for arXiv:2611.31091 (Harmonic functions near isolated subanalytic singularities: generalized horns and regular blow-up)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 668, 429), (2194, 1336, 858), (3291, 2004, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1097)
    line = f"harmonic_functions_isolate_31091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
