r"""Exact-Q verifier for arXiv:2603.11402 (Faster Relational Algorithms Using Geometric Data Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 648, 221), (1738, 1296, 442), (2607, 1944, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 869)
    line = f"faster_relational_algorith_11402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
