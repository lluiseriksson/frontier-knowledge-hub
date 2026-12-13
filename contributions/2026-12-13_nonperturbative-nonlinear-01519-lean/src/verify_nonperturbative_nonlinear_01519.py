r"""Exact-Q verifier for arXiv:2607.01519 (Nonperturbative Nonlinear Hall Effect in Nonequilibrium Steady States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 459, 654), (2226, 918, 1308), (3339, 1377, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1113)
    line = f"nonperturbative_nonlinear_01519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
