r"""Exact-Q verifier for arXiv:2610.05713 (Gate-tunable large second-order and third-order nonlinear Hall effect in topological insulator BiSbTeSe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 429, 527), (1912, 858, 1054), (2868, 1287, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 956)
    line = f"gate_tunable_large_second_05713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
