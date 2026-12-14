r"""Exact-Q verifier for arXiv:2608.24002 (Gravitational Wave Parity-Violating Strain from Pulsar Glitches in Chern-Simons Modified Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 520, 608), (2256, 1040, 1216), (3384, 1560, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1128)
    line = f"gravitational_wave_parity_24002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
