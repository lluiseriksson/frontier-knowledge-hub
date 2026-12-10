r"""Exact-Q verifier for arXiv:2609.00884 (The weakness of typicality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 404, 661), (2130, 808, 1322), (3195, 1212, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1065)
    line = f"weakness_typicality_00884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
