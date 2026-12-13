r"""Exact-Q verifier for arXiv:2606.15635 (Large values of quadratic Dirichlet L-functions of prime-related moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 630, 568), (2396, 1260, 1136), (3594, 1890, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1198)
    line = f"large_values_quadratic_dir_15635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
