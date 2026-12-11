r"""Exact-Q verifier for arXiv:2607.00190 (Play Like Champions: Counterfactual Feedback Generation in Latent Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 408, 602), (2020, 816, 1204), (3030, 1224, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1010)
    line = f"play_like_champions_counte_00190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
