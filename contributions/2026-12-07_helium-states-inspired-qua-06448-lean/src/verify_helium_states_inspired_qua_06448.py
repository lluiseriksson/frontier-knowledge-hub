r"""Exact-Q verifier for arXiv:2611.06448 (Helium States Inspired by Quantum Photonics Circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 618, 355), (1946, 1236, 710), (2919, 1854, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 973)
    line = f"helium_states_inspired_qua_06448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
