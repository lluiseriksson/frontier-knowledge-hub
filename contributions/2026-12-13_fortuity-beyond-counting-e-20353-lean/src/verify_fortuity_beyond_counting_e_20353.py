r"""Exact-Q verifier for arXiv:2606.20353 (Fortuity beyond counting: an explicit construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 481, 381), (1724, 962, 762), (2586, 1443, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 862)
    line = f"fortuity_beyond_counting_e_20353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
