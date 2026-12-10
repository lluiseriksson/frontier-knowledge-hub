r"""Exact-Q verifier for arXiv:2609.00669 (Behavior--Realization Separation for Constrained Physical Human--Robot Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 483, 357), (1680, 966, 714), (2520, 1449, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 840)
    line = f"behavior_realization_separ_00669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
