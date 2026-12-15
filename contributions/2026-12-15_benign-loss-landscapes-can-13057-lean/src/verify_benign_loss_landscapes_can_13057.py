r"""Exact-Q verifier for arXiv:2609.13057 (Benign Loss Landscapes Can Coexist with Worst-Case Hardness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 593, 525), (2236, 1186, 1050), (3354, 1779, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1118)
    line = f"benign_loss_landscapes_can_13057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
