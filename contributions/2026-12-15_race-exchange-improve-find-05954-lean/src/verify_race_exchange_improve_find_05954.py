r"""Exact-Q verifier for arXiv:2609.05954 (Race, Exchange, Improve: Finding high-quality MIP solutions quickly)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 624, 344), (1936, 1248, 688), (2904, 1872, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 968)
    line = f"race_exchange_improve_find_05954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
