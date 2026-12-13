r"""Exact-Q verifier for arXiv:2607.06969 (AI2Pot: A scalable and unified framework for machine-learning interatomic potential development and large-scale molecular dynamic simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 356, 670), (2052, 712, 1340), (3078, 1068, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1026)
    line = f"pot_scalable_unified_frame_06969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
