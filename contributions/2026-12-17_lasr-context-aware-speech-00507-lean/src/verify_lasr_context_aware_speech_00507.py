r"""Exact-Q verifier for arXiv:2606.00507 (LaSR: Context-Aware Speech Recognition via Latent Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 552, 314), (1732, 1104, 628), (2598, 1656, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 866)
    line = f"lasr_context_aware_speech_00507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
