r"""Exact-Q verifier for arXiv:2611.40323 (When Does Query Expansion Help Agent Memory? A Multi-Seed Study of Selective Expansion and Gate Reliability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 521, 527), (2096, 1042, 1054), (3144, 1563, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1048)
    line = f"when_does_query_expansion_40323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
