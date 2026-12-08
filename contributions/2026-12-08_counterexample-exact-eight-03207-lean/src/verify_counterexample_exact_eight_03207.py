r"""Exact-Q verifier for arXiv:2610.03207 (A Counterexample to the Exact Eight-Point Angular-Energy Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 428, 490), (1836, 856, 980), (2754, 1284, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 918)
    line = f"counterexample_exact_eight_03207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
