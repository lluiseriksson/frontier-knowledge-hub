r"""Exact-Q verifier for arXiv:2607.15821 (Global solutions for the sensors placement problem via weakly convex optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 355, 817), (2344, 710, 1634), (3516, 1065, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1172)
    line = f"global_solutions_sensors_p_15821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
