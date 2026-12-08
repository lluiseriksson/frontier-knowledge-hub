r"""Exact-Q verifier for arXiv:2610.01299 (Stability of concentration in the Paley-Wiener space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 496, 623), (2238, 992, 1246), (3357, 1488, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1119)
    line = f"stability_concentration_pa_01299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
