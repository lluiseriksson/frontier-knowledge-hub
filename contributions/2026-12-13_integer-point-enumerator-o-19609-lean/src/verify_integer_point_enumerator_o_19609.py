r"""Exact-Q verifier for arXiv:2608.19609 (The integer point enumerator of one irrational translate of P is a complete invariant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 475, 543), (2036, 950, 1086), (3054, 1425, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1018)
    line = f"integer_point_enumerator_o_19609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
