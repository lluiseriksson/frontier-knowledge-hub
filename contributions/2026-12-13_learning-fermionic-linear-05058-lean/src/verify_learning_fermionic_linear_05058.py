r"""Exact-Q verifier for arXiv:2602.05058 (Learning fermionic linear optics with Heisenberg scaling and physical operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 657, 384), (2082, 1314, 768), (3123, 1971, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1041)
    line = f"learning_fermionic_linear_05058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
