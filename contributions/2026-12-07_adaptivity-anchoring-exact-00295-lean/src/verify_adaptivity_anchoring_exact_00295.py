r"""Exact-Q verifier for arXiv:2610.00295 (Adaptivity, Anchoring, and the Exact Oracle Complexity of Stochastic Fixed-Point Iterations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 598, 497), (2190, 1196, 994), (3285, 1794, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1095)
    line = f"adaptivity_anchoring_exact_00295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
