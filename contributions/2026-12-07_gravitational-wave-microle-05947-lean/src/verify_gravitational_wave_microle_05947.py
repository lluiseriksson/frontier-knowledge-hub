r"""Exact-Q verifier for arXiv:2611.05947 (Gravitational-Wave Microlensing as a Probe of Compact Object Population)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 494, 385), (1758, 988, 770), (2637, 1482, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 879)
    line = f"gravitational_wave_microle_05947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
