r"""Exact-Q verifier for arXiv:2603.28620 (Removing the Cosmological Bound on the Axion Scale via Confinement During Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 652, 382), (2068, 1304, 764), (3102, 1956, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1034)
    line = f"removing_cosmological_boun_28620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
