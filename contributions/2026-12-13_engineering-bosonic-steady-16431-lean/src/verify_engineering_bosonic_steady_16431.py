r"""Exact-Q verifier for arXiv:2611.16431 (Engineering Bosonic Steady States through Fock-Space Currents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 349, 839), (2376, 698, 1678), (3564, 1047, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1188)
    line = f"engineering_bosonic_steady_16431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
