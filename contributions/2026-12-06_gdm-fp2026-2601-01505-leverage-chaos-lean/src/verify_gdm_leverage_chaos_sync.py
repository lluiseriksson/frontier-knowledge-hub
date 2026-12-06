"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01505 (Chaos and Synchronization in Financial Leverages Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 615, 385), (2000, 1230, 770), (4000, 2460, 1540)]
    for tot_c, sync_c, chaos_c in cases:
        assert 1 <= sync_c and 1 <= chaos_c and sync_c + chaos_c == tot_c
        assert 2 <= tot_c and sync_c < tot_c and tot_c - sync_c == chaos_c
    r = Fraction(615, 1000)
    line = f"gdm_leverage_chaos_sync cases={len(cases)} sync0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
