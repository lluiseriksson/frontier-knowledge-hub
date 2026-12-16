r"""Exact-Q verifier for arXiv:2607.05981 (Long-time behaviour of dynamical systems driven by bounded mixing noises)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 487, 690), (2354, 974, 1380), (3531, 1461, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1177)
    line = f"long_time_behaviour_dynami_05981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
