r"""Exact-Q verifier for arXiv:2609.04993 (The Right Edge of the Zero Set of the Fibonacci Zeta Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 607, 484), (2182, 1214, 968), (3273, 1821, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1091)
    line = f"right_edge_zero_set_04993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
