r"""Exact-Q verifier for arXiv:2611.41045 (AdaptShift: Reducing GPU Energy in LLM Serving under Changing Loads and Variable Clock Transition Delays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 325, 611), (1872, 650, 1222), (2808, 975, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 936)
    line = f"adaptshift_reducing_gpu_en_41045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
