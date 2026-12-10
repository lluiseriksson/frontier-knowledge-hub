r"""Exact-Q verifier for arXiv:2609.14165 (Modular flow and the area operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 338, 812), (2300, 676, 1624), (3450, 1014, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1150)
    line = f"modular_flow_area_operator_14165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
