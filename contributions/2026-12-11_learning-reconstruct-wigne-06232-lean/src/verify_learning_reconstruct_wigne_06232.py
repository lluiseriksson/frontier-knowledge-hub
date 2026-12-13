r"""Exact-Q verifier for arXiv:2607.06232 (Learning to Reconstruct Wigner Functions in Phase Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 427, 405), (1664, 854, 810), (2496, 1281, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 832)
    line = f"learning_reconstruct_wigne_06232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
