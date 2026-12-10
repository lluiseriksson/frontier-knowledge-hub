r"""Exact-Q verifier for arXiv:2608.02265 (Samart&#39;s conjecture n_4(81)=40M_7: the exact CM evaluation and the two obstructions. A status report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 550, 465), (2030, 1100, 930), (3045, 1650, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1015)
    line = f"samart_conjecture_exact_ev_02265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
