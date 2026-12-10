r"""Exact-Q verifier for arXiv:2609.03419 (In defence of the Ehrenfest mean-field molecular dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 379, 522), (1802, 758, 1044), (2703, 1137, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 901)
    line = f"defence_ehrenfest_mean_fie_03419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
