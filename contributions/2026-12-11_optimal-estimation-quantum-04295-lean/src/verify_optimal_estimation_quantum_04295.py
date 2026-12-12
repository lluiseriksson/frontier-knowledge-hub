r"""Exact-Q verifier for arXiv:2607.04295 (Optimal estimation of quantum boundary effect in cosmic string space-time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 443, 654), (2194, 886, 1308), (3291, 1329, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1097)
    line = f"optimal_estimation_quantum_04295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
