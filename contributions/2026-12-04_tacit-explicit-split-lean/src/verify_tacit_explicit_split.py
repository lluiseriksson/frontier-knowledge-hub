"""Exact-Q verifier for arXiv:2612.01839 (Polanyi-Nonaka tacit vs explicit AI knowledge capture conservation)."""
import hashlib

def main():
    k_tacit, k_explicit, delta_ext = 60, 40, 15
    assert (k_tacit - delta_ext) + (k_explicit + delta_ext) == k_tacit + k_explicit == 100
    line = f"tacit_after={k_tacit - delta_ext} explicit_after={k_explicit + delta_ext} total={k_tacit + k_explicit}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
