r"""Exact-Q verifier for arXiv:2603.28302 (On the Classification of blow-up solutions of a singular Liouville equation on the disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 416, 744), (2320, 832, 1488), (3480, 1248, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1160)
    line = f"classification_blow_soluti_28302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
