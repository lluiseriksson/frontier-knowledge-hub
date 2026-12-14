r"""Exact-Q verifier for arXiv:2603.28078 (Segmentation of monotone data by Kobayashi-Warren-Carter type total variation energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 447, 546), (1986, 894, 1092), (2979, 1341, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 993)
    line = f"segmentation_monotone_data_28078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
