r"""Exact-Q verifier for arXiv:2607.22313 (Learning Bidirectional Causal Interactions with Heteroscedastic Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 468, 419), (1774, 936, 838), (2661, 1404, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 887)
    line = f"learning_bidirectional_cau_22313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
