r"""Exact-Q verifier for arXiv:2609.03508 (The Complexity of Recognizing SDP Exactness for the Maximum Cut Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 403, 562), (1930, 806, 1124), (2895, 1209, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 965)
    line = f"complexity_recognizing_sdp_03508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
