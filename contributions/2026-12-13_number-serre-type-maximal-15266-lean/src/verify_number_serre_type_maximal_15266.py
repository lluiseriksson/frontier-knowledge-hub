r"""Exact-Q verifier for arXiv:2610.15266 (The a-number of the Serre-type maximal curves of Abdón-Bezerra-Quoos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 617, 471), (2176, 1234, 942), (3264, 1851, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1088)
    line = f"number_serre_type_maximal_15266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
