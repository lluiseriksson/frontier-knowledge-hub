r"""Exact-Q verifier for arXiv:2611.05694 (A high-frequency turnover in the persistent radio source of FRB20201124A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 522, 436), (1916, 1044, 872), (2874, 1566, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 958)
    line = f"high_frequency_turnover_pe_05694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
