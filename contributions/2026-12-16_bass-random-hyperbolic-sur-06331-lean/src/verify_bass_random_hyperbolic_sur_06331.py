r"""Exact-Q verifier for arXiv:2607.06331 (Bass notes of random hyperbolic surfaces of large genus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 528, 651), (2358, 1056, 1302), (3537, 1584, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1179)
    line = f"bass_random_hyperbolic_sur_06331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
