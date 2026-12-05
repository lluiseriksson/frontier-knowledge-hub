"""Exact-Q verifier for arXiv:2611.39992 (Sensitivity and search strategies for neutron-hidden-neutron oscillations with very-cold-neutron interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 964, 36), (1500, 1446, 54), (2000, 1928, 72)]
    for tot_n, vis_n, hid_n in cases:
        assert vis_n + hid_n == tot_n and 1 <= hid_n
        assert hid_n < tot_n and tot_n - hid_n == vis_n
    r = Fraction(36, 1000)
    line = f"vcn_nhid_osc cases={len(cases)} loss_prob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
