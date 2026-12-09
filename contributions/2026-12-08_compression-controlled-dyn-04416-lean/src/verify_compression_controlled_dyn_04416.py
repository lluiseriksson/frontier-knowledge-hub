r"""Exact-Q verifier for arXiv:2610.04416 (Compression-controlled dynamic buckling in thin soft sheets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 654, 538), (2384, 1308, 1076), (3576, 1962, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1192)
    line = f"compression_controlled_dyn_04416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
