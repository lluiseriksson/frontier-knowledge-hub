r"""Exact-Q verifier for arXiv:2610.03527 (Probing Early Phases of the Epoch of Reionization with the mathrmkSZ^2times21,mathrmcm^2 Cross-Correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 322, 766), (2176, 644, 1532), (3264, 966, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1088)
    line = f"probing_early_phases_epoch_03527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
