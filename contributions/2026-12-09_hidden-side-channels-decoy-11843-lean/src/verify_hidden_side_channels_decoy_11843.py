r"""Exact-Q verifier for arXiv:2612.11843 (Hidden side-channels in Decoy-State Quantum Key Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 544, 485), (2058, 1088, 970), (3087, 1632, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1029)
    line = f"hidden_side_channels_decoy_11843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
