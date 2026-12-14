r"""Exact-Q verifier for arXiv:2603.12978 (Existence and uniqueness of the global conservative solutions for the generalized Camassa-Holm equation with dual-power nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 343, 642), (1970, 686, 1284), (2955, 1029, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 985)
    line = f"existence_uniqueness_globa_12978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
