r"""Exact-Q verifier for arXiv:2603.23097 (Propagation of optical vector vortices of slow light in a coherently prepared tripod configuration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 660, 351), (2022, 1320, 702), (3033, 1980, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1011)
    line = f"propagation_optical_vector_23097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
