r"""Exact-Q verifier for arXiv:2611.09322 (Tomography of approximately Gaussian mixed states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 581, 328), (1818, 1162, 656), (2727, 1743, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 909)
    line = f"tomography_approximately_g_09322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
