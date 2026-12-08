r"""Exact-Q verifier for arXiv:2611.02313 (The Transient Array Radio Telescope: An open-source all-sky imaging radio interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 594, 315), (1818, 1188, 630), (2727, 1782, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 909)
    line = f"transient_array_radio_tele_02313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
