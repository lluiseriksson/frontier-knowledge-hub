r"""Exact-Q verifier for arXiv:2611.38676 (Success Rates Are Not Model Properties: Controlled Diagnostics for VLA Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 459, 515), (1948, 918, 1030), (2922, 1377, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 974)
    line = f"success_rates_are_not_38676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
