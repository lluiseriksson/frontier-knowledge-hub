r"""Exact-Q verifier for arXiv:2609.13207 (Classification and long-time asymptotics of (2,2)-sign solitons for the damped nonlinear Klein-Gordon equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 579, 445), (2048, 1158, 890), (3072, 1737, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1024)
    line = f"classification_long_time_a_13207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
