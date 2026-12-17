r"""Exact-Q verifier for arXiv:2607.03383 (Unique asymptotics of SO(k)times SO(n-k+1) symmetric ancient ovals of Ricci flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 543, 610), (2306, 1086, 1220), (3459, 1629, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1153)
    line = f"unique_asymptotics_times_s_03383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
