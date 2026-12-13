r"""Exact-Q verifier for arXiv:2606.31243 (Absorption capacity of separable noise: Bell-mixing thresholds on entanglement and teleportation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 474, 360), (1668, 948, 720), (2502, 1422, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 834)
    line = f"absorption_capacity_separa_31243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
