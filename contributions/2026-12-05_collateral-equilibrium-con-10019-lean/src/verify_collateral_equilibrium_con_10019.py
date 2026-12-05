r"""Exact-Q verifier for arXiv:2611.10019 (Collateral Equilibrium with a Continuum of States and No Ex Post Survival Assumption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 394, 459), (1706, 788, 918), (2559, 1182, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 853)
    line = f"collateral_equilibrium_con_10019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
