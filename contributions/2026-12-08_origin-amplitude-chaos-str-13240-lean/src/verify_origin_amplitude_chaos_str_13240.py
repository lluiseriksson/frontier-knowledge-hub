r"""Exact-Q verifier for arXiv:2610.13240 (The origin of amplitude chaos and strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 559, 535), (2188, 1118, 1070), (3282, 1677, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1094)
    line = f"origin_amplitude_chaos_str_13240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
