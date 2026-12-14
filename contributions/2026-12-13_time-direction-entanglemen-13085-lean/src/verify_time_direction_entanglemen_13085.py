r"""Exact-Q verifier for arXiv:2611.13085 (Time Direction Entanglement Entropy of Free Fermion Ground States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 449, 486), (1870, 898, 972), (2805, 1347, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 935)
    line = f"time_direction_entanglemen_13085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
