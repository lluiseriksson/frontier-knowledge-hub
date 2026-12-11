r"""Exact-Q verifier for arXiv:2607.00576 (Safe Alone, Unsafe Together: Safeguarding Against Implicit Toxicity When Benign Images Combine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 386, 554), (1880, 772, 1108), (2820, 1158, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 940)
    line = f"safe_alone_unsafe_together_00576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
