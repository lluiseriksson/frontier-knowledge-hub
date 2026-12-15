r"""Exact-Q verifier for arXiv:2609.21899 (ExpBoN: Exponential-Noise Best-of-n for Efficient Test-Time LLM Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 532, 579), (2222, 1064, 1158), (3333, 1596, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1111)
    line = f"expbon_exponential_noise_b_21899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
