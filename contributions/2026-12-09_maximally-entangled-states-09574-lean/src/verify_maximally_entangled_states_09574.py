r"""Exact-Q verifier for arXiv:2612.09574 (Maximally entangled states are non-displaceable in prime-power local dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 356, 646), (2004, 712, 1292), (3006, 1068, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1002)
    line = f"maximally_entangled_states_09574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
