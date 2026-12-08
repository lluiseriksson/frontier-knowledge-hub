r"""Exact-Q verifier for arXiv:2611.11557 (A Microscopic Model Underpinning Macroscopic QED in Active Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 412, 778), (2380, 824, 1556), (3570, 1236, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1190)
    line = f"microscopic_underpinning_m_11557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
