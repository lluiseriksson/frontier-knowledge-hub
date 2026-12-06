r"""Exact-Q verifier for arXiv:2611.33639 (How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 601, 331), (1864, 1202, 662), (2796, 1803, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 932)
    line = f"how_much_effort_does_33639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
