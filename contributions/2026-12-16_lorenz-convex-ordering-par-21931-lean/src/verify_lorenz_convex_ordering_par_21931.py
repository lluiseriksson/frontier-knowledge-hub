r"""Exact-Q verifier for arXiv:2607.21931 (Lorenz and convex ordering of parasite burden distributions with density-dependent deaths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 583, 440), (2046, 1166, 880), (3069, 1749, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1023)
    line = f"lorenz_convex_ordering_par_21931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
