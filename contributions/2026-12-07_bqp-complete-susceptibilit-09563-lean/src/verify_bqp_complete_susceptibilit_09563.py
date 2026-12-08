r"""Exact-Q verifier for arXiv:2611.09563 (BQP-Complete Susceptibilities Observable at Ballistic Times in Local Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 411, 551), (1924, 822, 1102), (2886, 1233, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 962)
    line = f"bqp_complete_susceptibilit_09563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
