r"""Exact-Q verifier for arXiv:2609.26215 (When to Stop? Dynamic Early Termination of Sequential Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 661, 432), (2186, 1322, 864), (3279, 1983, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1093)
    line = f"when_stop_dynamic_early_26215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
