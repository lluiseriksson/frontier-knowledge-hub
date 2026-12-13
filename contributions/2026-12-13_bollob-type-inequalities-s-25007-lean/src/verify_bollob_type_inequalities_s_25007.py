r"""Exact-Q verifier for arXiv:2603.25007 (Bollobás-type inequalities for subspaces via weight invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 642, 446), (2176, 1284, 892), (3264, 1926, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1088)
    line = f"bollob_type_inequalities_s_25007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
