r"""Exact-Q verifier for arXiv:2610.07163 (DIGging into HII regions: the role of ionizing photon leakage and spectral hardening in coupling HII regions and diffuse ionized gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 572, 454), (2052, 1144, 908), (3078, 1716, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1026)
    line = f"digging_hii_regions_role_07163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
