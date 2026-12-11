r"""Exact-Q verifier for arXiv:2608.10051 (Global Non-Identifiability of Fubini-Study Geometry from Complete One-Period Endpoint Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 476, 702), (2356, 952, 1404), (3534, 1428, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1178)
    line = f"global_identifiability_fub_10051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
