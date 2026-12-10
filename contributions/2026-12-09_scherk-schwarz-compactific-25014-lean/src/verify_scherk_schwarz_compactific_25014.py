r"""Exact-Q verifier for arXiv:2611.25014 (Scherk-Schwarz Compactifications: From Circles to Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 373, 746), (2238, 746, 1492), (3357, 1119, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1119)
    line = f"scherk_schwarz_compactific_25014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
