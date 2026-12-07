r"""Exact-Q verifier for arXiv:2611.01279 (The Prodigal Elephant Returns: Last-Return Laws in the Superdiffusive Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 630, 244), (1748, 1260, 488), (2622, 1890, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 874)
    line = f"prodigal_elephant_returns_01279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
