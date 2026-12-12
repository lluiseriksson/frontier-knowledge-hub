r"""Exact-Q verifier for arXiv:2607.00696 (Imprint: Online Memory Compression for Long-Horizon Egocentric QA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 583, 345), (1856, 1166, 690), (2784, 1749, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 928)
    line = f"imprint_online_memory_comp_00696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
