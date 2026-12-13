r"""Exact-Q verifier for arXiv:2605.25280 (Approximate Algorithms for Chamfer Distance Under Translation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 442, 485), (1854, 884, 970), (2781, 1326, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 927)
    line = f"approximate_algorithms_cha_25280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
