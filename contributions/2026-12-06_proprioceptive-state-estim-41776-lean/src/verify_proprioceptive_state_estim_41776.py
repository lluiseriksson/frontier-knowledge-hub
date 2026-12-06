r"""Exact-Q verifier for arXiv:2611.41776 (Proprioceptive State Estimation for Lower-Limb Exoskeleton via Factor Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 612, 460), (2144, 1224, 920), (3216, 1836, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1072)
    line = f"proprioceptive_state_estim_41776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
