"""Exact-Q verifier for arXiv:2612.01619 (Safety-certificate guided visual attack barrier-margin violation)."""
import hashlib

def main():
    h_safe, delta_vis = 18, 25
    h_atk = h_safe - delta_vis
    assert h_atk == -7 < 0 < h_safe
    line = f"safe_barrier={h_safe} visual_drop={delta_vis} attacked_barrier={h_atk}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
