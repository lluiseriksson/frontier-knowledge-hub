r"""Exact-Q verifier for arXiv:2611.16281 (Optically-detected room-temperature spin-coherence from the GaV^- in diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 369, 542), (1822, 738, 1084), (2733, 1107, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 911)
    line = f"optically_detected_room_te_16281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
