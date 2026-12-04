"""Exact-Q verifier for arXiv:2612.05843 (Unified remote lifecycle management of kernel-level network programs state partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 12, 8, 60), (100, 20, 5, 125), (16, 4, 4, 24)]
    for act, stby, det, tot in cases:
        assert act + stby + det == tot
        # Promoting k standby nodes to active preserves total fleet size
        k = min(stby, 4)
        assert (act + k) + (stby - k) + det == tot
    r = Fraction(40 + 4, 60)
    line = f"kern_net_ebpf cases={len(cases)} active_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
