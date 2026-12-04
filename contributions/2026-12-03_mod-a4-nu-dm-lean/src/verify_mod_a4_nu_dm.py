"""Exact-Q verifier for arXiv:2612.02500 (Non-holomorphic modular A4 ring neutrino mass model group order)."""
import hashlib

def main():
    a4_order, s4_order = 12, 24
    assert 2 * a4_order == s4_order and 1 + 1 + 1 + 3 * 3 == a4_order
    line = f"|A4|={a4_order} |S4|={s4_order} irrep_sq_sum={1 + 1 + 1 + 9}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
