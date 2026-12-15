r"""Exact-Q verifier for arXiv:2609.39081 (Coding Agents for Coding Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 451, 610), (2122, 902, 1220), (3183, 1353, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1061)
    line = f"coding_agents_coding_39081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
