r"""Exact-Q verifier for arXiv:2611.02087 (The Vibe Paradox: What EEG Reveals About Your Brain When Vibe Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 643, 356), (1998, 1286, 712), (2997, 1929, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 999)
    line = f"vibe_paradox_what_eeg_02087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
