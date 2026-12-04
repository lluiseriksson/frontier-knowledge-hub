"""Exact-Q verifier for arXiv:2612.03842 (SYNAPSE indoor cognitive experiment session schedule)."""
import hashlib

def main():
    k, dt, dr = 12, 45, 15
    tot = k * dt + (k - 1) * dr
    assert tot == 705
    tot_next = (k + 1) * dt + k * dr
    assert tot_next - tot == dt + dr == 60
    line = f"k={k} total_s={tot} step_increment={dt + dr}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
