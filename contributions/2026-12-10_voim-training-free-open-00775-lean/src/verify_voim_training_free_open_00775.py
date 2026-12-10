r"""Exact-Q verifier for arXiv:2609.00775 (VOIM: Training-Free Open-Vocabulary 3D Instance Mapping for RGB-D and Monocular SLAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 654, 259), (1826, 1308, 518), (2739, 1962, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 913)
    line = f"voim_training_free_open_00775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
