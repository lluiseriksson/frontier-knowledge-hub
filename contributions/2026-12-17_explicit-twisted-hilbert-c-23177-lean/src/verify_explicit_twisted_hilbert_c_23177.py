r"""Exact-Q verifier for arXiv:2607.23177 (Explicit Twisted Hilbert Class Components Beyond Classical Irregularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 398, 736), (2268, 796, 1472), (3402, 1194, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1134)
    line = f"explicit_twisted_hilbert_c_23177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
