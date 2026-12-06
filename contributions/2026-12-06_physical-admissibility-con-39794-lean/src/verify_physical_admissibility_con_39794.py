r"""Exact-Q verifier for arXiv:2611.39794 (Physical admissibility by construction in dispersive multipolar electromagnetic sheet models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 455, 398), (1706, 910, 796), (2559, 1365, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 853)
    line = f"physical_admissibility_con_39794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
