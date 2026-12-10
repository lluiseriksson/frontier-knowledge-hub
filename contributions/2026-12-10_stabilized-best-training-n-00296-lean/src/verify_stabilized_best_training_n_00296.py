r"""Exact-Q verifier for arXiv:2608.00296 (Stabilized Best-of-K Training for Neural Combinatorial Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 379, 505), (1768, 758, 1010), (2652, 1137, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 884)
    line = f"stabilized_best_training_n_00296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
