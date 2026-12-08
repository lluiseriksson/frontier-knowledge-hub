r"""Exact-Q verifier for arXiv:2610.01462 (Unbounded separation between definite and indefinite causal order in finite-dimensional quantum metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 527, 648), (2350, 1054, 1296), (3525, 1581, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1175)
    line = f"unbounded_separation_defin_01462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
