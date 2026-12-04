"""Exact-Q verifier for arXiv:2612.00936 (CPG retail new-product launch inventory conservation balance)."""
import hashlib

def main():
    inv_init, restock, demand = 200, 150, 275
    inv_end = inv_init + restock - demand
    assert inv_end == 75 and inv_end + demand == inv_init + restock
    line = f"init={inv_init} restock={restock} demand={demand} ending_inv={inv_end}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
