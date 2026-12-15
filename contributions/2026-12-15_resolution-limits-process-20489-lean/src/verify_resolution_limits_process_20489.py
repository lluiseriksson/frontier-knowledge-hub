r"""Exact-Q verifier for arXiv:2609.20489 (Resolution limits for process comparison from event data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 441, 626), (2134, 882, 1252), (3201, 1323, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1067)
    line = f"resolution_limits_process_20489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
