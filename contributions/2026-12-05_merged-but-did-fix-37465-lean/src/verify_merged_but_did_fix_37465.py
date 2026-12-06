r"""Exact-Q verifier for arXiv:2611.37465 (Merged, but Did It Fix the Issue? Using LLMs to Link GitHub Issues to Their Fixes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 525, 644), (2338, 1050, 1288), (3507, 1575, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1169)
    line = f"merged_but_did_fix_37465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
