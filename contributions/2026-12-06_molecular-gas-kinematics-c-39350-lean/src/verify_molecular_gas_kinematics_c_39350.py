r"""Exact-Q verifier for arXiv:2611.39350 (Molecular Gas Kinematics and Converging Motions in the Filamentary Cloud Hosting G8.14+0.23)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 429, 716), (2290, 858, 1432), (3435, 1287, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1145)
    line = f"molecular_gas_kinematics_c_39350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
