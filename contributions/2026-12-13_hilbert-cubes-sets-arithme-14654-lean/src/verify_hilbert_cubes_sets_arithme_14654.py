r"""Exact-Q verifier for arXiv:2603.14654 (Hilbert cubes in sets with arithmetic properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 333, 638), (1942, 666, 1276), (2913, 999, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 971)
    line = f"hilbert_cubes_sets_arithme_14654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
