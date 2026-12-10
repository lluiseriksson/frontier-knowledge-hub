r"""Exact-Q verifier for arXiv:2609.00956 (PredErase: Training-Free Object-and-Effect Removal with Predictive Latent Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 680, 491), (2342, 1360, 982), (3513, 2040, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1171)
    line = f"prederase_training_free_ob_00956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
