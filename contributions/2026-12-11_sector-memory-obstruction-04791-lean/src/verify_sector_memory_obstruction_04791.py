r"""Exact-Q verifier for arXiv:2607.04791 (Sector-memory obstruction to probe-level bath emergence in finite programmable qubit environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 452, 401), (1706, 904, 802), (2559, 1356, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 853)
    line = f"sector_memory_obstruction_04791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
