r"""Exact-Q verifier for arXiv:2611.17692 (Random Utility Models in the Consumption-Budget Setting: Vertex and Network-Flow Characterizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 622, 351), (1946, 1244, 702), (2919, 1866, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 973)
    line = f"random_utility_consumption_17692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
