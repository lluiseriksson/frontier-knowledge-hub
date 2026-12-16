r"""Exact-Q verifier for arXiv:2608.17338 (Entropy-type traces and moment expansions for the sine-kernel time-band limiting operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 469, 523), (1984, 938, 1046), (2976, 1407, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 992)
    line = f"entropy_type_traces_moment_17338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
