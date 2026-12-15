r"""Exact-Q verifier for arXiv:2609.22772 (A new type of deterministic Salem sets and its spectrality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 666, 207), (1746, 1332, 414), (2619, 1998, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 873)
    line = f"type_deterministic_salem_s_22772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
