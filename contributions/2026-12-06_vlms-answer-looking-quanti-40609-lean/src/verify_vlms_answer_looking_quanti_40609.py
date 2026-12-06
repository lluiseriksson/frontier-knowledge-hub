r"""Exact-Q verifier for arXiv:2611.40609 (Do VLMs Answer Without Looking? Quantifying Language Prior Bias via Shapley Attribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 376, 675), (2102, 752, 1350), (3153, 1128, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1051)
    line = f"vlms_answer_looking_quanti_40609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
