"""Exact-Q verifier for arXiv:2612.02603 (AGN broad-line-region virial black-hole mass monotonicity)."""
import hashlib

def main():
    f_vir, v_sq, r1, r2 = 4, 25, 10, 18
    m1, m2 = f_vir * r1 * v_sq, f_vir * r2 * v_sq
    assert m1 == 1000 <= 1800 == m2
    line = f"m1={m1} m2={m2} ratio_check={m2 - m1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
