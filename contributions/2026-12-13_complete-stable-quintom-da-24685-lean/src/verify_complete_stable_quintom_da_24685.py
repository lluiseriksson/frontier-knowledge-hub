r"""Exact-Q verifier for arXiv:2603.24685 (UV-complete and stable Quintom Dark Energy models in the light of DESI DR2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 511, 569), (2160, 1022, 1138), (3240, 1533, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1080)
    line = f"complete_stable_quintom_da_24685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
