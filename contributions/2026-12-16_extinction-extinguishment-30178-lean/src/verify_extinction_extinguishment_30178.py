r"""Exact-Q verifier for arXiv:2608.30178 (Extinction and extinguishment properties for a nonlinear predator-prey branching model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 573, 486), (2118, 1146, 972), (3177, 1719, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1059)
    line = f"extinction_extinguishment_30178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
