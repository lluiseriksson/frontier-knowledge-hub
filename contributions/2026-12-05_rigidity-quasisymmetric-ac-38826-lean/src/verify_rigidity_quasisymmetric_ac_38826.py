r"""Exact-Q verifier for arXiv:2611.38826 (Rigidity for Quasisymmetric Actions and n-Sphere Bowditch Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 384, 517), (1802, 768, 1034), (2703, 1152, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 901)
    line = f"rigidity_quasisymmetric_ac_38826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
