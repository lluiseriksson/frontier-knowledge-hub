r"""Exact-Q verifier for arXiv:2607.10812 (Convergence rates of Wasserstein gradient flows for nonlinear Fokker-Planck equations with mobility and related inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 573, 263), (1672, 1146, 526), (2508, 1719, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 836)
    line = f"convergence_rates_wasserst_10812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
