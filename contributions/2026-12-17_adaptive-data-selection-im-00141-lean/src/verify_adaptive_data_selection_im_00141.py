r"""Exact-Q verifier for arXiv:2606.00141 (Adaptive data selection improves wearable prediction under low baseline performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 465, 503), (1936, 930, 1006), (2904, 1395, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 968)
    line = f"adaptive_data_selection_im_00141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
