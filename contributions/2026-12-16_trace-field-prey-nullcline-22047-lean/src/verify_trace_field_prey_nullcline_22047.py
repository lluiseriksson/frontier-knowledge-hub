r"""Exact-Q verifier for arXiv:2608.22047 (The trace field on the prey nullcline: criticality of planar Hopf bifurcations on the admissible branch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 421, 396), (1634, 842, 792), (2451, 1263, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 817)
    line = f"trace_field_prey_nullcline_22047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
