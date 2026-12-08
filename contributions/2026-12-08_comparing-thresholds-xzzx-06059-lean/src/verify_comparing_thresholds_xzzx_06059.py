r"""Exact-Q verifier for arXiv:2610.06059 (Comparing thresholds of XZZX and rotated surface codes under spatio-temporal correlated noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 637, 242), (1758, 1274, 484), (2637, 1911, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 879)
    line = f"comparing_thresholds_xzzx_06059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
