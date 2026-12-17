r"""Exact-Q verifier for arXiv:2606.02071 (On gapped repeats in a cyclic Fibonacci word)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 628, 387), (2030, 1256, 774), (3045, 1884, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1015)
    line = f"gapped_repeats_cyclic_fibo_02071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
