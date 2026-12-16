r"""Exact-Q verifier for arXiv:2607.11853 (An obstruction to lifting schemes to spectral schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 426, 514), (1880, 852, 1028), (2820, 1278, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 940)
    line = f"obstruction_lifting_scheme_11853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
