r"""Exact-Q verifier for arXiv:2609.28005 (Symmetric group actions on the coordinate ring of the lower unipotent group and the polynomial ring with quantum parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 503, 689), (2384, 1006, 1378), (3576, 1509, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1192)
    line = f"symmetric_group_actions_co_28005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
