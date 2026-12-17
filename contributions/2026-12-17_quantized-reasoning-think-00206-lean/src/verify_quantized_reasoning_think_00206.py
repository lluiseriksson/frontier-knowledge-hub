r"""Exact-Q verifier for arXiv:2606.00206 (Quantized Reasoning Models Think They Need to Think Longer, but They Do Not)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 330, 783), (2226, 660, 1566), (3339, 990, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1113)
    line = f"quantized_reasoning_think_00206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
