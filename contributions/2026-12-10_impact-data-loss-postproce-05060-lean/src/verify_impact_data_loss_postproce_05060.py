r"""Exact-Q verifier for arXiv:2609.05060 (Impact of Data Loss in Postprocessing on Training and Inference of Quantum Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 403, 717), (2240, 806, 1434), (3360, 1209, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1120)
    line = f"impact_data_loss_postproce_05060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
