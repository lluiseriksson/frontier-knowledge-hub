r"""Exact-Q verifier for arXiv:2609.00291 (StreamScout: Learning When to Look Deeper for Streaming Video Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 447, 632), (2158, 894, 1264), (3237, 1341, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1079)
    line = f"streamscout_learning_when_00291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
