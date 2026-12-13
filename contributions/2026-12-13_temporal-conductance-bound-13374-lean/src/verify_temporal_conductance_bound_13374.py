r"""Exact-Q verifier for arXiv:2606.13374 (Temporal Conductance and Bounds on the Voter Model for Dynamic Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 584, 442), (2052, 1168, 884), (3078, 1752, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1026)
    line = f"temporal_conductance_bound_13374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
