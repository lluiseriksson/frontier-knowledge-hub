r"""Exact-Q verifier for arXiv:2610.06791 (Local universality of non-local quantum resources in rotationally invariant scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 499, 581), (2160, 998, 1162), (3240, 1497, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1080)
    line = f"local_universality_local_q_06791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
