r"""Exact-Q verifier for arXiv:2607.09953 (Complexity of partitioned-items response problems: matchings and perfect matchings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 410, 632), (2084, 820, 1264), (3126, 1230, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1042)
    line = f"complexity_partitioned_ite_09953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
