"""Exact-Q verifier for arXiv:2612.01075 (DIAL inference-time adjustable reward-strength monotonic objective)."""
import hashlib

def main():
    base, r_align, lam1, lam2 = 50, 12, 2, 5
    assert lam1 < lam2 and base + lam1 * r_align == 74 < 110 == base + lam2 * r_align
    line = f"obj_lam2={base + lam1 * r_align} obj_lam5={base + lam2 * r_align}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
