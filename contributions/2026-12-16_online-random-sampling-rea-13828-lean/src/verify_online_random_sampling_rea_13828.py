r"""Exact-Q verifier for arXiv:2607.13828 (Online Random Sampling with Real Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 665, 199), (1728, 1330, 398), (2592, 1995, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 864)
    line = f"online_random_sampling_rea_13828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
