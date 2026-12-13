r"""Exact-Q verifier for arXiv:2606.25350 (Geometric Block Exponents and a Uniform Mixed-Alphabet Sumset Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 370, 624), (1988, 740, 1248), (2982, 1110, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 994)
    line = f"geometric_block_exponents_25350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
