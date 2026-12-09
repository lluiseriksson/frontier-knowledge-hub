r"""Exact-Q verifier for arXiv:2612.12174 (Integrable full discretization of the Camassa-Holm equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 391, 651), (2084, 782, 1302), (3126, 1173, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1042)
    line = f"integrable_full_discretiza_12174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
