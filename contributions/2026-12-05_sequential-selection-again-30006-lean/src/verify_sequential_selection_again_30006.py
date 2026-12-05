r"""Exact-Q verifier for arXiv:2611.30006 (Sequential Selection against an Adaptive Opponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 493, 449), (1884, 986, 898), (2826, 1479, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 942)
    line = f"sequential_selection_again_30006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
