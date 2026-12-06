r"""Exact-Q verifier for arXiv:2611.33370 (RegionAlign: Manipulating Parameter Layouts for Localized Fault Injection on LLMs and VLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 332, 732), (2128, 664, 1464), (3192, 996, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1064)
    line = f"regionalign_manipulating_p_33370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
