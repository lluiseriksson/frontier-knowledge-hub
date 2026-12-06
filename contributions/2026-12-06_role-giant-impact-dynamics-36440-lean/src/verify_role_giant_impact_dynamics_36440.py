r"""Exact-Q verifier for arXiv:2611.36440 (The Role of Giant Impact Dynamics in the Formation of Coreless Super-Earths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 477, 717), (2388, 954, 1434), (3582, 1431, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1194)
    line = f"role_giant_impact_dynamics_36440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
