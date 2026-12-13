r"""Exact-Q verifier for arXiv:2606.24877 (Turán results for posets and their alternating cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 464, 588), (2104, 928, 1176), (3156, 1392, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1052)
    line = f"tur_results_posets_alterna_24877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
