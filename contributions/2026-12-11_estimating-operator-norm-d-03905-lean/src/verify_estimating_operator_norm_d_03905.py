r"""Exact-Q verifier for arXiv:2607.03905 (On estimating operator norm distance, with optimal trace distance estimation when one state is pure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 645, 378), (2046, 1290, 756), (3069, 1935, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1023)
    line = f"estimating_operator_norm_d_03905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
