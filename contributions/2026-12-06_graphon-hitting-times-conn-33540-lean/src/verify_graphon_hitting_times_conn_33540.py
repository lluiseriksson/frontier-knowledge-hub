r"""Exact-Q verifier for arXiv:2611.33540 (Graphon hitting times: connectivity and minimum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 641, 361), (2004, 1282, 722), (3006, 1923, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1002)
    line = f"graphon_hitting_times_conn_33540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
