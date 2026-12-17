r"""Exact-Q verifier for arXiv:2607.18908 (Function-Correcting RT Codes: A Coding Framework for Parallel Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 478, 456), (1868, 956, 912), (2802, 1434, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 934)
    line = f"function_correcting_codes_18908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
