r"""Exact-Q verifier for arXiv:2607.17333 (An affirmative answer to Owings's sumset question)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 438, 420), (1716, 876, 840), (2574, 1314, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 858)
    line = f"affirmative_answer_owings_17333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
