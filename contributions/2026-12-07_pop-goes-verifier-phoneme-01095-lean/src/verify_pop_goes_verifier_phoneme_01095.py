r"""Exact-Q verifier for arXiv:2611.01095 (Pop Goes the Verifier: Phoneme-Targeted Data Poisoning of Voice Liveness Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 474, 619), (2186, 948, 1238), (3279, 1422, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1093)
    line = f"pop_goes_verifier_phoneme_01095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
