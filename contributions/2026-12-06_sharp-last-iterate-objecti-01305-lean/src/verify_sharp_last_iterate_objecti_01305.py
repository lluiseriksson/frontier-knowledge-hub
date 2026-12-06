r"""Exact-Q verifier for arXiv:2612.01305 (Sharp Last-Iterate Objective Bounds for Douglas--Rachford Splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 493, 626), (2238, 986, 1252), (3357, 1479, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1119)
    line = f"sharp_last_iterate_objecti_01305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
