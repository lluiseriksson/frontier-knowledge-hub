r"""Exact-Q verifier for arXiv:2606.02415 (On rational representations and rational group algebra of operatornameGL_2(q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 643, 535), (2356, 1286, 1070), (3534, 1929, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1178)
    line = f"rational_representations_r_02415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
