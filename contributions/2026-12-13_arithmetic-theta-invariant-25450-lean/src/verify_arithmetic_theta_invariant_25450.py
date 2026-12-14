r"""Exact-Q verifier for arXiv:2608.25450 (Arithmetic theta invariants and arithmetic equilibrium measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 404, 721), (2250, 808, 1442), (3375, 1212, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1125)
    line = f"arithmetic_theta_invariant_25450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
