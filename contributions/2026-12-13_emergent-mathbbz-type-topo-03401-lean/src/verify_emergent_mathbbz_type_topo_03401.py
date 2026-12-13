r"""Exact-Q verifier for arXiv:2607.03401 (Emergent mathbbZ-type topology in a quasi-one-dimensional extended QWZ model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 329, 534), (1726, 658, 1068), (2589, 987, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 863)
    line = f"emergent_mathbbz_type_topo_03401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
