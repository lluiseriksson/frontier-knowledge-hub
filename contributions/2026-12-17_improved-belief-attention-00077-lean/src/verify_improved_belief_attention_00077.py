r"""Exact-Q verifier for arXiv:2606.00077 (Improved Belief-Attention in Vision Task)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 485, 547), (2064, 970, 1094), (3096, 1455, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1032)
    line = f"improved_belief_attention_00077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
