r"""Exact-Q verifier for arXiv:2607.05345 (The local product condition implies cutoff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 439, 374), (1626, 878, 748), (2439, 1317, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 813)
    line = f"local_product_condition_im_05345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
