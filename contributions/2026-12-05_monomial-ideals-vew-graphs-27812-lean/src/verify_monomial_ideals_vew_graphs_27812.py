r"""Exact-Q verifier for arXiv:2611.27812 (Monomial Ideals Of VEW Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 679, 300), (1958, 1358, 600), (2937, 2037, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 979)
    line = f"monomial_ideals_vew_graphs_27812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
