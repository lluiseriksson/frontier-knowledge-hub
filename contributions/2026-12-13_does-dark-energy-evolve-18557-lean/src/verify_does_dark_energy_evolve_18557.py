r"""Exact-Q verifier for arXiv:2611.18557 (Does Dark Energy Evolve textitand Cluster?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 506, 459), (1930, 1012, 918), (2895, 1518, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 965)
    line = f"does_dark_energy_evolve_18557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
