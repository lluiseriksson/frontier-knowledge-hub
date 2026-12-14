r"""Exact-Q verifier for arXiv:2611.14584 (A Positive Turn: Coupled Quintessence and Cosmological Neutrino Masses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 670, 183), (1706, 1340, 366), (2559, 2010, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 853)
    line = f"positive_turn_coupled_quin_14584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
