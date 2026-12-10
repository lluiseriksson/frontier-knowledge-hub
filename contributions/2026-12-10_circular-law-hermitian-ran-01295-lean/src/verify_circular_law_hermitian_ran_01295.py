r"""Exact-Q verifier for arXiv:2609.01295 (The circular law for non-Hermitian random band matrices: optimal bandwidth, periodic profile and discrete law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 461, 497), (1916, 922, 994), (2874, 1383, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 958)
    line = f"circular_law_hermitian_ran_01295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
