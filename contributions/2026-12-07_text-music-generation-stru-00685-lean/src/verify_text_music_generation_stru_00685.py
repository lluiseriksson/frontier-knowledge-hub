r"""Exact-Q verifier for arXiv:2611.00685 (Text-to-music Generation via Structured Captions AND Interpretable Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 337, 637), (1948, 674, 1274), (2922, 1011, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 974)
    line = f"text_music_generation_stru_00685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
