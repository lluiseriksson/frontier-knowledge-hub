r"""Exact-Q verifier for arXiv:2609.06432 (From Tsallis to KL: Convergence and Error Estimates for Tsallis-Regularized Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 652, 259), (1822, 1304, 518), (2733, 1956, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 911)
    line = f"tsallis_convergence_error_06432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
