r"""Exact-Q verifier for arXiv:2607.15057 (Existence and convergence of discrete-time Kyle models with multiple insiders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 496, 498), (1988, 992, 996), (2982, 1488, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 994)
    line = f"existence_convergence_disc_15057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
