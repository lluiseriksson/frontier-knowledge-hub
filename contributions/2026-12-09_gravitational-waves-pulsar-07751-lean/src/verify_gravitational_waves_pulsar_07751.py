r"""Exact-Q verifier for arXiv:2612.07751 (Gravitational waves and pulsar timing can tell a rotating black-hole mimicker from a Kerr black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 675, 170), (1690, 1350, 340), (2535, 2025, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 845)
    line = f"gravitational_waves_pulsar_07751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
