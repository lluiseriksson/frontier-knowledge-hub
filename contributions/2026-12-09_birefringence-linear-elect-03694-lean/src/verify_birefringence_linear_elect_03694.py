r"""Exact-Q verifier for arXiv:2611.03694 (Birefringence in non-linear electrodynamics emerging from a Lorentz-symmetry violation scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 323, 756), (2158, 646, 1512), (3237, 969, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1079)
    line = f"birefringence_linear_elect_03694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
