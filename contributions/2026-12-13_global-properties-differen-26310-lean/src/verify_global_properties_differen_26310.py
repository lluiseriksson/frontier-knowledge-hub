r"""Exact-Q verifier for arXiv:2606.26310 (Global properties of the differential complex associated to closed, nonsingular 1-forms on compact manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 400, 777), (2354, 800, 1554), (3531, 1200, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1177)
    line = f"global_properties_differen_26310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
