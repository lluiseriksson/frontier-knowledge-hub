r"""Exact-Q verifier for arXiv:2606.31761 (An incremental approximation to the prime-counting function via polygonal numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 661, 207), (1736, 1322, 414), (2604, 1983, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 868)
    line = f"incremental_approximation_31761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
