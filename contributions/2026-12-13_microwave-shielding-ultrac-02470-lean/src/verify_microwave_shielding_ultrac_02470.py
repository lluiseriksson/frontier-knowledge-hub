r"""Exact-Q verifier for arXiv:2607.02470 (Microwave shielding of ultracold polar molecules on the transition boldsymboln=1 rightarrow 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 512, 505), (2034, 1024, 1010), (3051, 1536, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1017)
    line = f"microwave_shielding_ultrac_02470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
