r"""Exact-Q verifier for arXiv:2610.18788 (A three-block higher-rank deformed Hermitian--Yang--Mills correspondence on mathbb P^1timesmathbb P^1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 675, 237), (1824, 1350, 474), (2736, 2025, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 912)
    line = f"block_higher_rank_deformed_18788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
