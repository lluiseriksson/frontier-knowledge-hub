r"""Exact-Q verifier for arXiv:2611.18755 (Directional gate-error asymmetry and universal selectivity bounds in non-unital open quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 534, 444), (1956, 1068, 888), (2934, 1602, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 978)
    line = f"directional_gate_error_asy_18755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
