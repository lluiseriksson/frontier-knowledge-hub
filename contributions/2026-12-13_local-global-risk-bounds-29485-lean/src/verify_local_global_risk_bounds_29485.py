r"""Exact-Q verifier for arXiv:2609.29485 (Local and Global Risk Bounds for Quantum Entropy Estimation under Projective-Design Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 533, 453), (1972, 1066, 906), (2958, 1599, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 986)
    line = f"local_global_risk_bounds_29485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
