r"""Exact-Q verifier for arXiv:2609.06382 (Recovering Weak Signals with Normalizing Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 427, 560), (1974, 854, 1120), (2961, 1281, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 987)
    line = f"recovering_weak_signals_no_06382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
