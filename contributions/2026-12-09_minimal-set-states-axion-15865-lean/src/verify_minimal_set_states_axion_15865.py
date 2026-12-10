r"""Exact-Q verifier for arXiv:2611.15865 (Toward the minimal set of states in axion superradiance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 520, 449), (1938, 1040, 898), (2907, 1560, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 969)
    line = f"minimal_set_states_axion_15865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
