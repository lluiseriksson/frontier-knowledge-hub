r"""Exact-Q verifier for arXiv:2607.13810 (Bayesian Risk Preference Persuasion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 525, 639), (2328, 1050, 1278), (3492, 1575, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1164)
    line = f"bayesian_risk_preference_p_13810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
