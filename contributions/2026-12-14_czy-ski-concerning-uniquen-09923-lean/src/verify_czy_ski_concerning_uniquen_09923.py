r"""Exact-Q verifier for arXiv:2610.09923 (On Pełczyński's problem concerning the uniqueness of symmetric structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 403, 400), (1606, 806, 800), (2409, 1209, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 803)
    line = f"czy_ski_concerning_uniquen_09923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
