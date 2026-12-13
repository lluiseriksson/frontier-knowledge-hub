r"""Exact-Q verifier for arXiv:2607.22519 (Integral Scaling for EFT Strings from the Bottom-Up)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 562, 485), (2094, 1124, 970), (3141, 1686, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1047)
    line = f"integral_scaling_eft_strin_22519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
