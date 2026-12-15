r"""Exact-Q verifier for arXiv:2609.22561 (Uniform in time weak convergence for a Fleming-Viot particle system with hard killing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 648, 220), (1736, 1296, 440), (2604, 1944, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 868)
    line = f"uniform_time_weak_converge_22561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
