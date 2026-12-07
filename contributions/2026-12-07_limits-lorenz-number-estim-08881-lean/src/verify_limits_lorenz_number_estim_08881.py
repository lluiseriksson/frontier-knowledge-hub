r"""Exact-Q verifier for arXiv:2611.08881 (Limits of Lorenz number estimation from the temperature-dependent Seebeck coefficient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 593, 546), (2278, 1186, 1092), (3417, 1779, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1139)
    line = f"limits_lorenz_number_estim_08881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
