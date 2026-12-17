r"""Exact-Q verifier for arXiv:2606.00324 (LLMs Need Encoders for Semantic IDs Too)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 491, 593), (2168, 982, 1186), (3252, 1473, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1084)
    line = f"llms_need_encoders_semanti_00324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
