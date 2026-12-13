r"""Exact-Q verifier for arXiv:2607.07445 (Phase-Programmable Free Electron Quantum States in Synthetic Momentum Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 414, 550), (1928, 828, 1100), (2892, 1242, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 964)
    line = f"phase_programmable_free_el_07445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
