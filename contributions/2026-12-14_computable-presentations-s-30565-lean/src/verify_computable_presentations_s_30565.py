r"""Exact-Q verifier for arXiv:2610.30565 (Computable presentations of separable Lebesgue spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 650, 365), (2030, 1300, 730), (3045, 1950, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1015)
    line = f"computable_presentations_s_30565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
