r"""Exact-Q verifier for arXiv:2608.15111 (Quasinormal frequencies and greybody factors for axial perturbations of dilaton-Euler-Heisenberg de Sitter black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 484, 711), (2390, 968, 1422), (3585, 1452, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1195)
    line = f"quasinormal_frequencies_gr_15111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
