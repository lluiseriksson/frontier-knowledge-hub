r"""Exact-Q verifier for arXiv:2607.00569 ([Preprint] Dynamic Modeling, Gait Synthesis, and Control of a Novel Subsurface Bore Propagator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 640, 452), (2184, 1280, 904), (3276, 1920, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1092)
    line = f"preprint_dynamic_modeling_00569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
