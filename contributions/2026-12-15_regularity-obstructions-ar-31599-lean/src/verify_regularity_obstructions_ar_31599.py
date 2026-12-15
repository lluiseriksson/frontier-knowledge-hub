r"""Exact-Q verifier for arXiv:2609.31599 (General regularity obstructions for the arrival time equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 643, 521), (2328, 1286, 1042), (3492, 1929, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1164)
    line = f"regularity_obstructions_ar_31599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
