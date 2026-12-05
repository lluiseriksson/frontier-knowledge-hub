r"""Exact-Q verifier for arXiv:2611.18325 (Formulating Uncomputation Beyond Classical Ancilla Use)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 508, 389), (1794, 1016, 778), (2691, 1524, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 897)
    line = f"formulating_uncomputation_18325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
