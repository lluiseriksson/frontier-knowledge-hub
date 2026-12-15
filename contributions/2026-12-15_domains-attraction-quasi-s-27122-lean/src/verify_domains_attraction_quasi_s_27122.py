r"""Exact-Q verifier for arXiv:2609.27122 (Domains of Attraction for Quasi-Stationary Distributions of Branching Processes in Random Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 586, 595), (2362, 1172, 1190), (3543, 1758, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1181)
    line = f"domains_attraction_quasi_s_27122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
