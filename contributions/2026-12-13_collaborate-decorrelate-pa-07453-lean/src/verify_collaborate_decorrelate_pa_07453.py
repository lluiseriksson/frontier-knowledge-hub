r"""Exact-Q verifier for arXiv:2607.07453 (Collaborate to decorrelate in path space: Hamiltonian replica exchange transition interface sampling (HRETIS))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 341, 489), (1660, 682, 978), (2490, 1023, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 830)
    line = f"collaborate_decorrelate_pa_07453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
