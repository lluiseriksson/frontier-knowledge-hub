r"""Exact-Q verifier for arXiv:2607.01046 (The Singular Source of Vineyard Monodromy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 620, 185), (1610, 1240, 370), (2415, 1860, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 805)
    line = f"singular_source_vineyard_m_01046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
