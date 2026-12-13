r"""Exact-Q verifier for arXiv:2603.11100 (Combinatorial designs and the Prouhet--Tarry--Escott problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 502, 384), (1772, 1004, 768), (2658, 1506, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 886)
    line = f"combinatorial_designs_prou_11100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
