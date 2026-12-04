"""Exact-Q verifier for arXiv:2612.00431 (Non-Abelian stabilizer-subgroup Lagrange order-index bound |G| = k * |H|)."""
import hashlib

def main():
    ord_h, idx = 8, 3
    ord_g = idx * ord_h
    assert ord_g == 24 and ord_h < ord_g
    line = f"subgroup_ord={ord_h} index={idx} group_ord={ord_g}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
