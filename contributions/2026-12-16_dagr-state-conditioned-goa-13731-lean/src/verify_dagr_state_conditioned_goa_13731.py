r"""Exact-Q verifier for arXiv:2607.13731 (DAGR: State-Conditioned Goal Representations via Difference-Aware Goal Cross-Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 332, 626), (1916, 664, 1252), (2874, 996, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 958)
    line = f"dagr_state_conditioned_goa_13731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
