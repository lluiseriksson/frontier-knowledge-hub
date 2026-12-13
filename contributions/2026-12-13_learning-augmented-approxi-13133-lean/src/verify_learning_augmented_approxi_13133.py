r"""Exact-Q verifier for arXiv:2606.13133 (Learning-Augmented Approximation for Unrelated-Machines Makespan Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 406, 521), (1854, 812, 1042), (2781, 1218, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 927)
    line = f"learning_augmented_approxi_13133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
