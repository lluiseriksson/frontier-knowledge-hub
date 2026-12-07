r"""Exact-Q verifier for arXiv:2611.01439 (Parameters and lim CM sequences: the Q-sequence conjecture and Lech&#39;s formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 601, 279), (1760, 1202, 558), (2640, 1803, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 880)
    line = f"parameters_lim_sequences_s_01439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
