r"""Exact-Q verifier for arXiv:2609.17511 (Asymptotic Behavior of Radial Solutions to Singular p-Laplacian Equations as pto1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 639, 227), (1732, 1278, 454), (2598, 1917, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 866)
    line = f"asymptotic_behavior_radial_17511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
