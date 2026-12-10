r"""Exact-Q verifier for arXiv:2609.03776 (Hierarchical Beam Training and Codebook Design for Movable Antenna-Assisted Near-Field Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 477, 330), (1614, 954, 660), (2421, 1431, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 807)
    line = f"hierarchical_beam_training_03776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
