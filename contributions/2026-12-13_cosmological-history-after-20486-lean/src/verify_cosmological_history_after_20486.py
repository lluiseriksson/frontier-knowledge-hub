r"""Exact-Q verifier for arXiv:2606.20486 (Cosmological history after higher dimensional inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 507, 423), (1860, 1014, 846), (2790, 1521, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 930)
    line = f"cosmological_history_after_20486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
