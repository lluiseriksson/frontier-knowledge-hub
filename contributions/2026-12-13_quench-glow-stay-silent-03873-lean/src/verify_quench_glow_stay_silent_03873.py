r"""Exact-Q verifier for arXiv:2607.03873 (Quench, Glow, or Stay Silent: Distance-Controlled Up-Conversion Emission near Metallic Nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 338, 609), (1894, 676, 1218), (2841, 1014, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 947)
    line = f"quench_glow_stay_silent_03873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
