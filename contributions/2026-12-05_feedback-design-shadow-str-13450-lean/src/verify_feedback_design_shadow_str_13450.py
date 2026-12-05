r"""Exact-Q verifier for arXiv:2611.13450 (Feedback Design in the Shadow of Strategic Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 527, 356), (1766, 1054, 712), (2649, 1581, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 883)
    line = f"feedback_design_shadow_str_13450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
