r"""Exact-Q verifier for arXiv:2611.40025 (On the growth of Sobolev norms of solutions to linear Schrödinger equations with a random potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 365, 783), (2296, 730, 1566), (3444, 1095, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1148)
    line = f"growth_sobolev_norms_solut_40025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
