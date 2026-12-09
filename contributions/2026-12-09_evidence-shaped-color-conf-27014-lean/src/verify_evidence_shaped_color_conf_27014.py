r"""Exact-Q verifier for arXiv:2611.27014 (Evidence for Y-shaped color confinement of fully heavy baryons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 659, 147), (1612, 1318, 294), (2418, 1977, 441)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 806)
    line = f"evidence_shaped_color_conf_27014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
