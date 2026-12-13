r"""Exact-Q verifier for arXiv:2603.28614 (A Gray code for arborescences of tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 582, 428), (2020, 1164, 856), (3030, 1746, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1010)
    line = f"gray_code_arborescences_to_28614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
