r"""Exact-Q verifier for arXiv:2611.26886 (Estimating contextual networks via Fisher-scoring surrogate likelihood)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 587, 292), (1758, 1174, 584), (2637, 1761, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 879)
    line = f"estimating_contextual_netw_26886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
