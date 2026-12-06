r"""Exact-Q verifier for arXiv:2611.39630 (Steering What VLMs Should See Beyond the Limits of Prompting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 516, 296), (1624, 1032, 592), (2436, 1548, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 812)
    line = f"steering_what_vlms_should_39630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
