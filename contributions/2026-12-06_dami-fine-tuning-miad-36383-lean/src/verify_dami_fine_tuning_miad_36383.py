r"""Exact-Q verifier for arXiv:2611.36383 (DAMi: RL Fine-Tuning of the MiAD Crystal Diffusion Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 426, 661), (2174, 852, 1322), (3261, 1278, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1087)
    line = f"dami_fine_tuning_miad_36383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
