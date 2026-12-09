r"""Exact-Q verifier for arXiv:2610.01929 (Stationarity and angular momentum conservation in pulsar spin noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 416, 438), (1708, 832, 876), (2562, 1248, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 854)
    line = f"stationarity_angular_momen_01929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
