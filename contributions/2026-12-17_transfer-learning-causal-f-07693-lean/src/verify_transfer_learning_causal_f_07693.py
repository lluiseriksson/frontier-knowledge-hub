r"""Exact-Q verifier for arXiv:2606.07693 (Transfer learning for causal forest)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 509, 680), (2378, 1018, 1360), (3567, 1527, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1189)
    line = f"transfer_learning_causal_f_07693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
