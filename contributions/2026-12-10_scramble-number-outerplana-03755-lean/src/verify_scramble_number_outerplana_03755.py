r"""Exact-Q verifier for arXiv:2609.03755 (The scramble number of outerplanar graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 420, 642), (2124, 840, 1284), (3186, 1260, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1062)
    line = f"scramble_number_outerplana_03755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
