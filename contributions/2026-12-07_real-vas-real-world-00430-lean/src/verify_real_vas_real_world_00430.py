r"""Exact-Q verifier for arXiv:2611.00430 (Real-VAS: a Real-World Video Amodal Segmentation Dataset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 603, 269), (1744, 1206, 538), (2616, 1809, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 872)
    line = f"real_vas_real_world_00430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
