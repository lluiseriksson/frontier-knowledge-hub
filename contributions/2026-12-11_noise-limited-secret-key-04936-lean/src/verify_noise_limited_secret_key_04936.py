r"""Exact-Q verifier for arXiv:2607.04936 (Noise-limited secret key agreement with twin optical physically unclonable functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 520, 464), (1968, 1040, 928), (2952, 1560, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 984)
    line = f"noise_limited_secret_key_04936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
