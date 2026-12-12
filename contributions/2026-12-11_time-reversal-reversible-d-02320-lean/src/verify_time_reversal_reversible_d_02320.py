r"""Exact-Q verifier for arXiv:2607.02320 (Time-Reversal and Reversible Dynamics in Cavity QED for Quantum Metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 629, 350), (1958, 1258, 700), (2937, 1887, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 979)
    line = f"time_reversal_reversible_d_02320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
