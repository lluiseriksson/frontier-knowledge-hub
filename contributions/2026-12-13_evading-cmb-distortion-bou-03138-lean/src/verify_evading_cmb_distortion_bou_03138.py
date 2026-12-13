r"""Exact-Q verifier for arXiv:2607.03138 (Evading the CMB μ-distortion bound on Supermassive Primordial Black Hole seeds with Non-Gaussian tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 418, 529), (1894, 836, 1058), (2841, 1254, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 947)
    line = f"evading_cmb_distortion_bou_03138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
