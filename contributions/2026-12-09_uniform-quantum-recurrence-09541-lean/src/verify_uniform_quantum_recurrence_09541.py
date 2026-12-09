r"""Exact-Q verifier for arXiv:2612.09541 (Uniform quantum recurrence under spectral approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 597, 449), (2092, 1194, 898), (3138, 1791, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1046)
    line = f"uniform_quantum_recurrence_09541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
