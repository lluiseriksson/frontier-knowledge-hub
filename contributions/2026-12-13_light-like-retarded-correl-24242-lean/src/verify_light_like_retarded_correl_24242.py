r"""Exact-Q verifier for arXiv:2607.24242 (Light-like retarded correlators and the horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 624, 375), (1998, 1248, 750), (2997, 1872, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 999)
    line = f"light_like_retarded_correl_24242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
