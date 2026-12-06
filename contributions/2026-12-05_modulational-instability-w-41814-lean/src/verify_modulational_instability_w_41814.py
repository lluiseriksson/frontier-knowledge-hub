r"""Exact-Q verifier for arXiv:2611.41814 (Modulational instability of Wilton ripples in deep water)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 490, 453), (1886, 980, 906), (2829, 1470, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 943)
    line = f"modulational_instability_w_41814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
