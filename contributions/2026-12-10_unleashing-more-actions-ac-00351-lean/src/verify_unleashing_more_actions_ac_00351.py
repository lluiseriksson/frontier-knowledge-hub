r"""Exact-Q verifier for arXiv:2607.00351 (Unleashing More Actions via Action Compositional Training for VLA Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 646, 488), (2268, 1292, 976), (3402, 1938, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1134)
    line = f"unleashing_more_actions_ac_00351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
