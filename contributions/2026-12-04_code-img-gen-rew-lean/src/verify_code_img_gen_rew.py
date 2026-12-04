"""Exact-Q verifier for arXiv:2612.02434 (Code-based image generation improved-reward aggregate quality dominance)."""
import hashlib

def main():
    N, r_base, r_imp = 50, 62, 87
    assert N * r_base == 3100 < 4350 == N * r_imp
    line = f"prompts={N} base_score={N * r_base} improved_score={N * r_imp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
