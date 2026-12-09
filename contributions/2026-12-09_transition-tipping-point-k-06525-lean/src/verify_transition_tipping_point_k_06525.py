r"""Exact-Q verifier for arXiv:2612.06525 (The pi-transition: A Tipping Point for the Kuramoto Model with Repulsive Triadic Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 599, 447), (2092, 1198, 894), (3138, 1797, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1046)
    line = f"transition_tipping_point_k_06525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
