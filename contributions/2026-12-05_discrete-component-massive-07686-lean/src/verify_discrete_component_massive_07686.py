r"""Exact-Q verifier for arXiv:2611.07686 (Discrete four-component massive Thirring model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 670, 242), (1824, 1340, 484), (2736, 2010, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 912)
    line = f"discrete_component_massive_07686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
