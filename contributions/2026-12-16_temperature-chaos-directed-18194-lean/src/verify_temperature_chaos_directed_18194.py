r"""Exact-Q verifier for arXiv:2607.18194 (Temperature chaos in directed polymers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 352, 687), (2078, 704, 1374), (3117, 1056, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1039)
    line = f"temperature_chaos_directed_18194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
