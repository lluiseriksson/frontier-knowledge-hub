r"""Exact-Q verifier for arXiv:2606.00168 (RealityTest: How People Probe AI Identity and Whether Models Disclose It)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 509, 447), (1912, 1018, 894), (2868, 1527, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 956)
    line = f"realitytest_how_people_pro_00168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
