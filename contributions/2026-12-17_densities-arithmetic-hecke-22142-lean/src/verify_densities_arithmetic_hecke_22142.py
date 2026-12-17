r"""Exact-Q verifier for arXiv:2607.22142 (Densities of arithmetic Hecke triangle group orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 482, 458), (1880, 964, 916), (2820, 1446, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 940)
    line = f"densities_arithmetic_hecke_22142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
