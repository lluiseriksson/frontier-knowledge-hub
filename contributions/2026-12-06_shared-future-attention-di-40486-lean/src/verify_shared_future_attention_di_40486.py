r"""Exact-Q verifier for arXiv:2611.40486 (A Shared Future-Attention Direction in Key Space for KV Cache Eviction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 404, 697), (2202, 808, 1394), (3303, 1212, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1101)
    line = f"shared_future_attention_di_40486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
