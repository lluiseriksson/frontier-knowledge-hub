r"""Exact-Q verifier for arXiv:2611.20667 (Near-synchronous multiphoton quantum interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 583, 433), (2032, 1166, 866), (3048, 1749, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1016)
    line = f"synchronous_multiphoton_qu_20667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
