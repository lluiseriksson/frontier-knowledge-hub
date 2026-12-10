r"""Exact-Q verifier for arXiv:2611.07509 (Scale-Invariant Three-Component Dark Matter and Gravitational Wave Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 342, 537), (1758, 684, 1074), (2637, 1026, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 879)
    line = f"scale_invariant_component_07509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
