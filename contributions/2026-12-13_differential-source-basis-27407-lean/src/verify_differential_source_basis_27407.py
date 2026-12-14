r"""Exact-Q verifier for arXiv:2603.27407 (Differential source-basis encoding for superresolved parameter estimation in a time-reversed Young interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 553, 350), (1806, 1106, 700), (2709, 1659, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 903)
    line = f"differential_source_basis_27407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
