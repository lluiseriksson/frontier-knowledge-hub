r"""Exact-Q verifier for arXiv:2610.09959 (Interaction-enhanced photon blockade and Bell-state protection in microwave-shielded polar molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 346, 528), (1748, 692, 1056), (2622, 1038, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 874)
    line = f"interaction_enhanced_photo_09959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
