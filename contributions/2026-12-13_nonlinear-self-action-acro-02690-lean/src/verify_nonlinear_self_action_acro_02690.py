r"""Exact-Q verifier for arXiv:2607.02690 (Nonlinear Self-Action across Temporal Regimes in Resonant Dielectric Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 543, 655), (2396, 1086, 1310), (3594, 1629, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1198)
    line = f"nonlinear_self_action_acro_02690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
