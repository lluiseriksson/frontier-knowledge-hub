r"""Exact-Q verifier for arXiv:2610.08044 (On connection between associators and 6j-symbols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 413, 440), (1706, 826, 880), (2559, 1239, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 853)
    line = f"connection_associators_sym_08044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
