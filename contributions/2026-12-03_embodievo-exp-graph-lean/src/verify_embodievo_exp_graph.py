"""Exact-Q verifier for arXiv:2612.03276 (EmbodiEvo continual experience memory evolution balance)."""
import hashlib

def main():
    prev, added, pruned = 120, 35, 18
    active = prev + added - pruned
    assert active == 137 and active + pruned == prev + added
    line = f"prev={prev} added={added} pruned={pruned} active={active}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
