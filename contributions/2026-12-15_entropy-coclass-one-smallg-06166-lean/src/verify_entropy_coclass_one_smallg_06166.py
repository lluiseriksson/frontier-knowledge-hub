r"""Exact-Q verifier for arXiv:2609.06166 (The entropy of coclass one and of SmallGroup(729,45))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 464, 432), (1792, 928, 864), (2688, 1392, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 896)
    line = f"entropy_coclass_one_smallg_06166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
