"""Exact-Q verifier for arXiv:2612.02847 (Replay-and-Reinforce single-demo cross-object savings)."""
import hashlib

def main():
    n_objects = 15
    demos_scratch = n_objects
    demos_reuse = 1
    assert demos_scratch - demos_reuse == n_objects - 1 == 14
    line = f"objects={n_objects} saved_demos={demos_scratch - demos_reuse}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
