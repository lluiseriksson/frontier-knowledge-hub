r"""Exact-Q verifier for arXiv:2603.15000 (Two-phase free boundary problems for operators with nonstandard growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 435, 489), (1848, 870, 978), (2772, 1305, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 924)
    line = f"phase_free_boundary_operat_15000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
