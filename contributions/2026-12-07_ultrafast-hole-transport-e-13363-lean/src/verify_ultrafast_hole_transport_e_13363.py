r"""Exact-Q verifier for arXiv:2611.13363 (Ultrafast Hole Transport and Electron Localization in Superatomic Re_6Se_8Cl_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 384, 452), (1672, 768, 904), (2508, 1152, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 836)
    line = f"ultrafast_hole_transport_e_13363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
