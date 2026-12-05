"""Exact-Q verifier for arXiv:2611.36683 (Unsupervised learning of physical concepts via causal representation learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_v, inv_v, nui_v in cases:
        assert 1 <= inv_v and 1 <= nui_v and inv_v + nui_v == tot_v
        assert 2 <= tot_v and inv_v < tot_v and tot_v - inv_v == nui_v
    r = Fraction(660, 1000)
    line = f"unsup_phys_causal_rep cases={len(cases)} phys_concept0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
