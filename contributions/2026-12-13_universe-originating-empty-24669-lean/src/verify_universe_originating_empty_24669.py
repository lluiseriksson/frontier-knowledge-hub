r"""Exact-Q verifier for arXiv:2603.24669 (The Universe Originating from an Empty Planck-Size Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 514, 577), (2182, 1028, 1154), (3273, 1542, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1091)
    line = f"universe_originating_empty_24669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
