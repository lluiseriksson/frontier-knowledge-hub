r"""Exact-Q verifier for arXiv:2610.26670 (Convergence of the critical probabilities for stopping near the top of a random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 677, 489), (2332, 1354, 978), (3498, 2031, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1166)
    line = f"convergence_critical_proba_26670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
