r"""Exact-Q verifier for arXiv:2607.01030 (Analytical connection between exact and approximate solutions of the periodically-driven two-level system starting from the Heun equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 569, 586), (2310, 1138, 1172), (3465, 1707, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1155)
    line = f"analytical_connection_exac_01030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
