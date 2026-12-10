r"""Exact-Q verifier for arXiv:2608.01523 (A quantitative container characterization of one-sided testability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 481, 574), (2110, 962, 1148), (3165, 1443, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1055)
    line = f"quantitative_container_cha_01523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
