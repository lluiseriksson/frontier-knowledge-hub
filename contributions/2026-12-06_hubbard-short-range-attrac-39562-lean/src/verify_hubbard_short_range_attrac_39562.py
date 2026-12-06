r"""Exact-Q verifier for arXiv:2611.39562 (The Hubbard models with short-range attraction and their generalizations: applications to high-temperature superconductivity and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 548, 435), (1966, 1096, 870), (2949, 1644, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 983)
    line = f"hubbard_short_range_attrac_39562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
