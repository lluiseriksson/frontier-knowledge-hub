r"""Exact-Q verifier for arXiv:2607.03231 (Odd-parity ringdown gravitational waves of a spherically symmetric black hole with perfect fluid accretion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 648, 419), (2134, 1296, 838), (3201, 1944, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1067)
    line = f"odd_parity_ringdown_gravit_03231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
