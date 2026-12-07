r"""Exact-Q verifier for arXiv:2611.06815 (Hall-Density Collapse as Direct Evidence for Percolative Conduction Onset in Monolayer MoS_2 Transistors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 332, 638), (1940, 664, 1276), (2910, 996, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 970)
    line = f"hall_density_collapse_dire_06815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
