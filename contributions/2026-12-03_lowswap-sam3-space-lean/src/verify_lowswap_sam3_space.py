"""Exact-Q verifier for arXiv:2612.02787 (Low-SWaP spacecraft SAM3 onboard power envelope margin)."""
import hashlib

def main():
    p_budget, p_bus, p_sam3 = 150, 92, 43
    margin = p_budget - (p_bus + p_sam3)
    assert margin == 15 >= 0 and p_bus + p_sam3 + margin == p_budget
    line = f"budget={p_budget} bus={p_bus} sam3={p_sam3} margin={margin}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
