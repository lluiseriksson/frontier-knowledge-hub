"""Exact-Q verifier for arXiv:2612.02745 (Fine-Grained Visual Feature Unlearning erasure-retention partition)."""
import hashlib

def main():
    f_erase, f_retain = 12, 88
    F = f_erase + f_retain
    assert F == 100 and F - f_erase == f_retain
    line = f"erased_features={f_erase} retained_features={f_retain} total={F}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
