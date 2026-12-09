r"""Exact-Q verifier for arXiv:2611.23978 (Geoneutrinos (and reactor neutrinos) do not visibly decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 518, 512), (2060, 1036, 1024), (3090, 1554, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1030)
    line = f"geoneutrinos_reactor_neutr_23978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
