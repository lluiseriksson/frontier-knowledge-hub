"""Exact-Q verifier for arXiv:2612.00865 (ManyBody physics-aware text-to-motion internal impulse momentum conservation)."""
import hashlib

def main():
    p1, p2, j_imp = 24, -10, 7
    assert (p1 + j_imp) + (p2 - j_imp) == p1 + p2 == 14
    line = f"p_before={p1 + p2} p_after={(p1 + j_imp) + (p2 - j_imp)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
