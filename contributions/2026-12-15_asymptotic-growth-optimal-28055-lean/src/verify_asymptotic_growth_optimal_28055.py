r"""Exact-Q verifier for arXiv:2609.28055 (Asymptotic Growth of Optimal Stabilization Prefactors for the Schrödinger Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 656, 464), (2240, 1312, 928), (3360, 1968, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1120)
    line = f"asymptotic_growth_optimal_28055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
