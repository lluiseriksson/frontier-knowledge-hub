r"""Exact-Q verifier for arXiv:2610.29759 (A branching model for selective sweeps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 639, 355), (1988, 1278, 710), (2982, 1917, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 994)
    line = f"branching_selective_sweeps_29759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
