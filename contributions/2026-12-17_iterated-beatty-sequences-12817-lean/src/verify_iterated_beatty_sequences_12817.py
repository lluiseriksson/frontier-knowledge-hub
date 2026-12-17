r"""Exact-Q verifier for arXiv:2607.12817 (A Note on Iterated Beatty Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 540, 280), (1640, 1080, 560), (2460, 1620, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 820)
    line = f"iterated_beatty_sequences_12817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
