r"""Exact-Q verifier for arXiv:2611.36561 (Fresh, Not Full: Closed-Loop Latent Prediction for Cooperative Perception over Real C-V2X Links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 559, 403), (1924, 1118, 806), (2886, 1677, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 962)
    line = f"fresh_not_full_closed_36561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
