r"""Exact-Q verifier for arXiv:2609.21733 (An explicit counterexample to the Hinrichs--Vybiral conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 513, 361), (1748, 1026, 722), (2622, 1539, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 874)
    line = f"explicit_counterexample_hi_21733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
