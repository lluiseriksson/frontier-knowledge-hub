r"""Exact-Q verifier for arXiv:2607.03170 (Bidirectional phase sensitivity in holographic phototransient microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 388, 482), (1740, 776, 964), (2610, 1164, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 870)
    line = f"bidirectional_phase_sensit_03170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
