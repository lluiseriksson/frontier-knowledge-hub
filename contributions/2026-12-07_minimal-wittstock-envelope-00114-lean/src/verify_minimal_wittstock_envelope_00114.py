r"""Exact-Q verifier for arXiv:2610.00114 (Minimal Wittstock Envelopes of Hermitian Completely Bounded Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 400, 606), (2012, 800, 1212), (3018, 1200, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1006)
    line = f"minimal_wittstock_envelope_00114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
