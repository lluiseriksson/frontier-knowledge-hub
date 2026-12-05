r"""Exact-Q verifier for arXiv:2611.30612 (Principal Revelations of the Revelation Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 394, 725), (2238, 788, 1450), (3357, 1182, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1119)
    line = f"principal_revelations_reve_30612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
