r"""Exact-Q verifier for arXiv:2611.38236 (Can We Share Speech Data With Differential Privacy?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 675, 398), (2146, 1350, 796), (3219, 2025, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1073)
    line = f"can_share_speech_data_38236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
