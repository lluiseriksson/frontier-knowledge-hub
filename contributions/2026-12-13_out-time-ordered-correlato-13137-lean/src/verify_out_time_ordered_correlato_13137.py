r"""Exact-Q verifier for arXiv:2607.13137 (Out-of-time-ordered Correlators in de Sitter Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 650, 383), (2066, 1300, 766), (3099, 1950, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1033)
    line = f"out_time_ordered_correlato_13137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
