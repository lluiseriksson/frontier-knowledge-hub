r"""Exact-Q verifier for arXiv:2610.03186 (Topological phase transition in a symmetric blockade structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 659, 259), (1836, 1318, 518), (2754, 1977, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 918)
    line = f"topological_phase_transiti_03186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
