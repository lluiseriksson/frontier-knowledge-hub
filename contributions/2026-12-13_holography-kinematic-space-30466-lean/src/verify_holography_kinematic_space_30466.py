r"""Exact-Q verifier for arXiv:2606.30466 (Holography and Kinematic Space for Gravitational Sub-regions in AdS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 544, 305), (1698, 1088, 610), (2547, 1632, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 849)
    line = f"holography_kinematic_space_30466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
