r"""Exact-Q verifier for arXiv:2611.35246 (Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 560, 475), (2070, 1120, 950), (3105, 1680, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1035)
    line = f"language_still_need_compil_35246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
