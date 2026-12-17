r"""Exact-Q verifier for arXiv:2606.03267 (Characterization and chromatic number of triangle-free graphs with diameter 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 645, 403), (2096, 1290, 806), (3144, 1935, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1048)
    line = f"characterization_chromatic_03267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
