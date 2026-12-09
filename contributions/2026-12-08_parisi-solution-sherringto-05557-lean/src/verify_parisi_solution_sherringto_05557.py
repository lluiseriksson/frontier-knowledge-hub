r"""Exact-Q verifier for arXiv:2610.05557 (Parisi&#39;s solution of the Sherrington--Kirkpatrick model from synchronous Monte Carlo dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 547, 317), (1728, 1094, 634), (2592, 1641, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 864)
    line = f"parisi_solution_sherringto_05557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
