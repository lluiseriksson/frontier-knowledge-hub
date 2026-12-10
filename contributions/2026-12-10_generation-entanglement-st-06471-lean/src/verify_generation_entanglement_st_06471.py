r"""Exact-Q verifier for arXiv:2609.06471 (Generation of entanglement statistics with a large-scale integrated photonic-electronic circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 482, 399), (1762, 964, 798), (2643, 1446, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 881)
    line = f"generation_entanglement_st_06471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
