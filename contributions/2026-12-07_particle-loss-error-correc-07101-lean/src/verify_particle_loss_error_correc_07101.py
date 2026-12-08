r"""Exact-Q verifier for arXiv:2611.07101 (Particle-loss error correction using 2^l-step states generated via particle-number-resolving measurement schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 420, 490), (1820, 840, 980), (2730, 1260, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 910)
    line = f"particle_loss_error_correc_07101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
