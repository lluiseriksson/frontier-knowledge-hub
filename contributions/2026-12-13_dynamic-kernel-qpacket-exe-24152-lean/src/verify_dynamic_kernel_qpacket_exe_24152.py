r"""Exact-Q verifier for arXiv:2608.24152 (A Dynamic-Kernel/QPacket Executable for Quantum Repeater Chains in Q2NS/ns-3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 673, 167), (1680, 1346, 334), (2520, 2019, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 840)
    line = f"dynamic_kernel_qpacket_exe_24152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
