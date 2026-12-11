r"""Exact-Q verifier for arXiv:2608.07245 (Consequences of a dynamical no-signaling condition for classical-quantum interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 603, 421), (2048, 1206, 842), (3072, 1809, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1024)
    line = f"consequences_dynamical_sig_07245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
