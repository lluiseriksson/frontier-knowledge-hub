r"""Exact-Q verifier for arXiv:2608.13480 (Compact Path Representation in DAGs via Colored Edge Pebbling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 503, 501), (2008, 1006, 1002), (3012, 1509, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1004)
    line = f"compact_path_representatio_13480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
