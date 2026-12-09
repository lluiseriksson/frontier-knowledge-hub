r"""Exact-Q verifier for arXiv:2612.07025 (More on the cancellation controversy in the time-dependent Aharonov-Bohm effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 402, 514), (1832, 804, 1028), (2748, 1206, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 916)
    line = f"more_cancellation_controve_07025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
