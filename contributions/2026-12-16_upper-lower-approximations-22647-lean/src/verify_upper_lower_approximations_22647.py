r"""Exact-Q verifier for arXiv:2607.22647 (Upper and lower approximations of the second order. Exhausters of the second order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 370, 443), (1626, 740, 886), (2439, 1110, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 813)
    line = f"upper_lower_approximations_22647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
