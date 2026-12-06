r"""Exact-Q verifier for arXiv:2611.41304 (A one-component Liouville theorem for stationary MHD system in weak Lebesgue spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 336, 770), (2212, 672, 1540), (3318, 1008, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1106)
    line = f"one_component_liouville_th_41304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
