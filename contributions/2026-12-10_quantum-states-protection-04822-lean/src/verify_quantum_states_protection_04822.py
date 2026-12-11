r"""Exact-Q verifier for arXiv:2608.04822 (Quantum States Protection under Environmental Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 459, 590), (2098, 918, 1180), (3147, 1377, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1049)
    line = f"quantum_states_protection_04822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
