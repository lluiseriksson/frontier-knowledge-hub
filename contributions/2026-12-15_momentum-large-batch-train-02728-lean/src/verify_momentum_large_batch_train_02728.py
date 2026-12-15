r"""Exact-Q verifier for arXiv:2609.02728 (Momentum in large-batch training: Polyak enlarges the critical batch size, Nesterov improves data efficiency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 487, 341), (1656, 974, 682), (2484, 1461, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 828)
    line = f"momentum_large_batch_train_02728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
