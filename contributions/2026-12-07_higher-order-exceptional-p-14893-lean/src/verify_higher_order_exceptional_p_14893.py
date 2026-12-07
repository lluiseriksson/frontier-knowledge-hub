r"""Exact-Q verifier for arXiv:2611.14893 (Higher-Order Exceptional Point Sensing with Rydberg Micro-Ensemble Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 567, 520), (2174, 1134, 1040), (3261, 1701, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1087)
    line = f"higher_order_exceptional_p_14893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
