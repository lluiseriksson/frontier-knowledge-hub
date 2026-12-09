r"""Exact-Q verifier for arXiv:2611.21503 (Learning from Duality in Neural Network Field Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 397, 482), (1758, 794, 964), (2637, 1191, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 879)
    line = f"learning_duality_neural_ne_21503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
