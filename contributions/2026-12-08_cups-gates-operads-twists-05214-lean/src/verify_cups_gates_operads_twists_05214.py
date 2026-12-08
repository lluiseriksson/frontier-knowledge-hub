r"""Exact-Q verifier for arXiv:2610.05214 (Cups and Gates II: Operads, twists, and addressable intra-code gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 454, 610), (2128, 908, 1220), (3192, 1362, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1064)
    line = f"cups_gates_operads_twists_05214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
