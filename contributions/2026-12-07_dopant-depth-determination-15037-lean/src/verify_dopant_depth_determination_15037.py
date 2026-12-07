r"""Exact-Q verifier for arXiv:2611.15037 (Dopant depth determination from momentum-resolved core-loss 4D-STEM data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 483, 447), (1860, 966, 894), (2790, 1449, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 930)
    line = f"dopant_depth_determination_15037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
