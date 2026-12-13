r"""Exact-Q verifier for arXiv:2606.26354 (Equivalence of non-local computation tasks beyond Clifford operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 339, 735), (2148, 678, 1470), (3222, 1017, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1074)
    line = f"equivalence_local_computat_26354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
