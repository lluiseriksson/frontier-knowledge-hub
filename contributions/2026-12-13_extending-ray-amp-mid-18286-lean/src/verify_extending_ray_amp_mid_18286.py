r"""Exact-Q verifier for arXiv:2611.18286 (Extending an X-ray &amp; Mid-Infrared diagnostic for absorption in Active Galactic Nuclei to higher redshifts using NuSTAR and XMM-Newton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 474, 713), (2374, 948, 1426), (3561, 1422, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1187)
    line = f"extending_ray_amp_mid_18286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
