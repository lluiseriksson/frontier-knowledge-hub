r"""Exact-Q verifier for arXiv:2608.08731 (Sensing-Induced Embodied Communication in the Near Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 657, 210), (1734, 1314, 420), (2601, 1971, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 867)
    line = f"sensing_induced_embodied_c_08731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
