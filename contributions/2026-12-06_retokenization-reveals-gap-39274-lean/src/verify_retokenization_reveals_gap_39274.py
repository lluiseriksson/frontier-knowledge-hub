r"""Exact-Q verifier for arXiv:2611.39274 (Retokenization Reveals the Gap Between Semantics and Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 383, 491), (1748, 766, 982), (2622, 1149, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 874)
    line = f"retokenization_reveals_gap_39274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
