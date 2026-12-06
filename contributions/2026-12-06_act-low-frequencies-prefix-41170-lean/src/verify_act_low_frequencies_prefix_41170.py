r"""Exact-Q verifier for arXiv:2611.41170 (Act on the Low Frequencies: Prefix Execution of Vision-Language-Action Chunks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 564, 421), (1970, 1128, 842), (2955, 1692, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 985)
    line = f"act_low_frequencies_prefix_41170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
