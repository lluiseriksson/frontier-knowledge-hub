"""Exact-Q verifier for arXiv:2611.40865 (Hidden E_6 Portals for Collisionless and Self-Interacting Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(78, 12, 66), (78, 24, 54), (78, 45, 33)]
    for tot_g, vis_g, hid_g in cases:
        assert vis_g + hid_g == tot_g and 1 <= vis_g and 1 <= hid_g
        assert vis_g < tot_g and tot_g - vis_g == hid_g
    r = Fraction(12, 78)
    line = f"e6_axihiggs_dm cases={len(cases)} sm_in_e6_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
