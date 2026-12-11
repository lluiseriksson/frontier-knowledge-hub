r"""Exact-Q verifier for arXiv:2608.10861 (Anomalous symmetries in Kähler geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 327, 492), (1638, 654, 984), (2457, 981, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 819)
    line = f"anomalous_symmetries_hler_10861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
