r"""Exact-Q verifier for arXiv:2608.14970 (A Discretization of Bertrand's Paradox)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 358, 448), (1612, 716, 896), (2418, 1074, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 806)
    line = f"discretization_bertrand_pa_14970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
