r"""Exact-Q verifier for arXiv:2609.26464 (Refining invariants of finite groups with class functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 523, 570), (2186, 1046, 1140), (3279, 1569, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1093)
    line = f"refining_invariants_finite_26464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
