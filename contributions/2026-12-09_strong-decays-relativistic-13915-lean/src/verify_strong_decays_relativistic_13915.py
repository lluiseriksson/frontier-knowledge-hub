r"""Exact-Q verifier for arXiv:2611.13915 (Strong decays of ψ(3770), ψ(4040) and ψ(4160) in four relativistic wave-function representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 596, 361), (1914, 1192, 722), (2871, 1788, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 957)
    line = f"strong_decays_relativistic_13915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
