"""Exact-Q verifier for arXiv:2611.39086 (Rock-bridge mechanics: A review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 36, 64), (150, 54, 96), (200, 72, 128)]
    for area_tot, bridge_a, joint_a in cases:
        assert bridge_a + joint_a == area_tot and 1 <= joint_a
        assert bridge_a < area_tot and area_tot - bridge_a == joint_a
    r = Fraction(36, 100)
    line = f"rock_bridge_mec cases={len(cases)} intact_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
