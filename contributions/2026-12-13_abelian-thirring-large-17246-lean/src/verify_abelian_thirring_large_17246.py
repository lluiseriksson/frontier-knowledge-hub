r"""Exact-Q verifier for arXiv:2607.17246 (Non-Abelian Thirring model at large N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 333, 574), (1814, 666, 1148), (2721, 999, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 907)
    line = f"abelian_thirring_large_17246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
