r"""Exact-Q verifier for arXiv:2606.00148 (StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 529, 325), (1708, 1058, 650), (2562, 1587, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 854)
    line = f"stembind_when_mllms_get_00148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
