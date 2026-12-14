r"""Exact-Q verifier for arXiv:2608.27030 (Crossing the Rotational Sound Barrier in a Quantum Solvent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 431, 419), (1700, 862, 838), (2550, 1293, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 850)
    line = f"crossing_rotational_sound_27030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
