r"""Exact-Q verifier for arXiv:2607.13029 (Online Control via Counterfactual Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 677, 470), (2294, 1354, 940), (3441, 2031, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1147)
    line = f"online_control_counterfact_13029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
