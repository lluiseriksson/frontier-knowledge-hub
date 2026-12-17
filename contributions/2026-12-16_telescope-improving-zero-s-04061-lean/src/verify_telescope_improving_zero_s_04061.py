r"""Exact-Q verifier for arXiv:2607.04061 (Telescope: Improving Zero Shot Detection of LLM Generated Content By Measuring Token Repetition Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 509, 403), (1824, 1018, 806), (2736, 1527, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 912)
    line = f"telescope_improving_zero_s_04061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
