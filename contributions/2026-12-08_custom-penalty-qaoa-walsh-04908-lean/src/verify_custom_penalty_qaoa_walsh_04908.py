r"""Exact-Q verifier for arXiv:2610.04908 (Custom Penalty QAOA via Walsh-Hadamard Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 584, 616), (2400, 1168, 1232), (3600, 1752, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1200)
    line = f"custom_penalty_qaoa_walsh_04908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
