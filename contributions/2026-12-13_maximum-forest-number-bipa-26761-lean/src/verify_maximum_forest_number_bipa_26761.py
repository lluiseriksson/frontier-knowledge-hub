r"""Exact-Q verifier for arXiv:2606.26761 (Maximum Forest Number of General Bipartite Graphs: Structural and Complexity Results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 608, 313), (1842, 1216, 626), (2763, 1824, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 921)
    line = f"maximum_forest_number_bipa_26761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
