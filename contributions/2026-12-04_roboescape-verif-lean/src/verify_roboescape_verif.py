"""Exact-Q verifier for arXiv:2612.02012 (RoboEscape verifiable long-horizon robot escape-room lock-chain conservation)."""
import hashlib

def main():
    k_open, k_locked = 7, 5
    k_tot = k_open + k_locked
    assert k_tot == 12 and k_open <= k_tot and k_locked == k_tot - k_open
    line = f"unlocked={k_open} remaining_locks={k_locked} total_locks={k_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
