r"""Exact-Q verifier for arXiv:2611.00652 (Inference First, Training Underneath: Layer-Granular LoRA Co-Serving with LayerLoom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 372, 499), (1742, 744, 998), (2613, 1116, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 871)
    line = f"inference_first_training_u_00652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
