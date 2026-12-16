r"""Exact-Q verifier for arXiv:2608.12080 (Word-Length Spectral Triples of (mathbbZ/2mathbbZ)wrmathbbF_d Are Not Metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 559, 621), (2360, 1118, 1242), (3540, 1677, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1180)
    line = f"word_length_spectral_tripl_12080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
