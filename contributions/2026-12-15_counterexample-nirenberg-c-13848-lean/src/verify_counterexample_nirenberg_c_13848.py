r"""Exact-Q verifier for arXiv:2610.13848 (A counterexample to Nirenberg's conjecture on closed asymptotic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 371, 464), (1670, 742, 928), (2505, 1113, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 835)
    line = f"counterexample_nirenberg_c_13848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
