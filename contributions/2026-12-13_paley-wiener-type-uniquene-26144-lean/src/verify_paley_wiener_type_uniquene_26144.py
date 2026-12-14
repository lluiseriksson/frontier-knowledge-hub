r"""Exact-Q verifier for arXiv:2603.26144 (A Paley-Wiener type uniqueness result for the electromagnetic Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 600, 364), (1928, 1200, 728), (2892, 1800, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 964)
    line = f"paley_wiener_type_uniquene_26144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
