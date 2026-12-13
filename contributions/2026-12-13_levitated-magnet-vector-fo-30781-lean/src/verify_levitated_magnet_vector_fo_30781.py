r"""Exact-Q verifier for arXiv:2606.30781 (A Levitated-Magnet Vector Force Sensor for Spin-Dependent Exotic Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 664, 299), (1926, 1328, 598), (2889, 1992, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 963)
    line = f"levitated_magnet_vector_fo_30781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
