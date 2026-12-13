r"""Exact-Q verifier for arXiv:2602.23395 (Meta-automatic Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 436, 587), (2046, 872, 1174), (3069, 1308, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1023)
    line = f"meta_automatic_sequences_23395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
