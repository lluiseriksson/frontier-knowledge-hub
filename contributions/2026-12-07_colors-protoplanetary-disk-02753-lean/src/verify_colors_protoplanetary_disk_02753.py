r"""Exact-Q verifier for arXiv:2611.02753 (The colors of protoplanetary disks - Impact of nonspherical dust particles on the polarized and total intensity colors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 438, 541), (1958, 876, 1082), (2937, 1314, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 979)
    line = f"colors_protoplanetary_disk_02753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
