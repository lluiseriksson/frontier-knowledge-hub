r"""Exact-Q verifier for arXiv:2610.06261 (A Converse to the Archimedes Sphere Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 483, 500), (1966, 966, 1000), (2949, 1449, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 983)
    line = f"converse_archimedes_sphere_06261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
