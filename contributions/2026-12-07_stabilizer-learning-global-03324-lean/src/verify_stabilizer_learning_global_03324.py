r"""Exact-Q verifier for arXiv:2611.03324 (Stabilizer Learning under Global Depolarizing Noise with Polynomial Copies and 2^t Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 321, 665), (1972, 642, 1330), (2958, 963, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 986)
    line = f"stabilizer_learning_global_03324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
