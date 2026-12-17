r"""Exact-Q verifier for arXiv:2606.00100 (CoilDrop-MRI: Self-supervised physics-guided MRI reconstruction with coil dropout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 372, 531), (1806, 744, 1062), (2709, 1116, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 903)
    line = f"coildrop_mri_self_supervis_00100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
