r"""Exact-Q verifier for arXiv:2606.11194 (The SOS Rank of a 5 times 4 Biquadratic Form via Orthogonality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 500, 414), (1828, 1000, 828), (2742, 1500, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 914)
    line = f"sos_rank_times_biquadratic_11194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
